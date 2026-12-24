"""External QA evaluation. Default mode only prints the proposed configurations."""

import argparse, csv, hashlib, json, sys
from pathlib import Path
from statistics import mean

HERE = Path(__file__).resolve().parent
LB = ("current", "local", "wide", "sliding_window", "full")
SC = (
    "current",
    "sliding_window",
    "reuse_local_ema",
    "keep_auto",
    "rank_diversity",
    "rank_coverage",
    "rank_query",
)


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--dataset", choices=["longbench", "scbench", "ruler"], default="longbench")
    p.add_argument("--input", type=Path, required=True)
    p.add_argument("--model", type=Path, default=Path("model"))
    p.add_argument("--mode", default="plan", choices=("plan", "selection", "generate"))
    p.add_argument("--history", choices=("reference", "generated"), default="reference")
    p.add_argument("--skip", type=int, default=0)
    p.add_argument("--limit", type=int, default=50)
    p.add_argument("--out", type=Path)
    p.add_argument("--legacy50", action="store_true")
    args = p.parse_args()
    multi = args.dataset == "scbench"
    if args.limit < 1 or args.skip < 0 or (not multi and args.history != "reference"):
        p.error("Invalid range or history")
    names = SC if multi else LB
    if args.legacy50:
        hashes = {
            q.split()[1]: q.split()[0] for q in (HERE / "inputs.sha256").read_text().splitlines()
        }
        if (
            args.dataset != "longbench"
            or args.limit != 50
            or args.skip
            or sha(args.input) != hashes.get(args.input.name)
        ):
            p.error(
                "Archive comparison requires the exact archived 50-row input file, skip=0 and limit=50"
            )
    plan = []
    for m in names:
        backend = "reference" if m == "full" else "packed" if multi else "two_tier"
        entry = dict(
            name=m,
            selector="local" if m == "wide" else m,
            backend=backend,
            before=1 if m == "wide" else 2,
            after=12 if m == "wide" else 8,
            budget=1.0 if m == "full" else 0.125,
        )
        plan.append(entry)
    if args.mode == "plan":
        print(
            json.dumps(
                dict(
                    dataset=args.dataset,
                    task=args.input.stem,
                    history=args.history,
                    skip=args.skip,
                    limit=args.limit,
                    length=32768,
                    mode="plan",
                    runs=plan,
                ),
                indent=2,
            )
        )
        return
    if not args.out or args.out.exists():
        p.error("Choose a new output directory")
    if not args.input.is_file():
        p.error("Missing local JSONL")
    if not (args.model / "tokenizer.json").is_file():
        p.error("Missing tokenizer.json")
    if sys.flags.optimize:
        p.error("Use Python without -O")
    # Use the exact evaluated runtime without replacing the team's top-level package.
    sys.path.insert(0, str(HERE / "runtime"))
    from trajkv import run as runner

    if multi:
        from ranking import Ranker

        for m in SC:
            if m.startswith("rank_"):
                runner.SELECTORS[m] = lambda key: Ranker(key.removeprefix("rank_"))
    args.out.mkdir(parents=True)
    gpu = args.mode == "generate"
    info = dict(
        dataset=args.dataset,
        task=args.input.stem,
        input_sha256=sha(args.input),
        script_sha256=sha(Path(__file__)),
        selector_sha256=sha(HERE / "ranking.py"),
        source=runner.source_digest(),
        mode=args.mode,
        history=args.history,
        skip=args.skip,
        limit=args.limit,
        length=32768,
        page_size=64,
        max_new_tokens=64,
        seed=107,
        plans=plan,
        status="running",
    )
    log = args.out / "protocol.json"
    log.write_text(json.dumps(info, indent=2))
    result = []
    paired = None
    anchor = None
    for e in plan:
        name = e["name"]
        dest = args.out / name
        options = [
            "--config",
            str(HERE / "settings.json"),
            "--dataset",
            args.dataset,
            "--input",
            str(args.input),
            "--model",
            str(args.model),
            "--mode",
            args.mode,
            "--selector",
            e["selector"],
            "--backend",
            e["backend"],
            "--skip-docs",
            str(args.skip),
            "--limit",
            str(args.limit),
            "--before",
            str(e["before"]),
            "--after",
            str(e["after"]),
            "--budget",
            str(e["budget"]),
            "--history-mode",
            args.history,
            "--out",
            str(dest),
        ]
        if gpu:
            options += ["--device", "cuda", "--benchmark"]
        cfg = runner.parse(options)
        runner.run(cfg)
        meta = json.loads((dest / "run.json").read_text())
        turns = list(map(json.loads, (dest / "turns.jsonl").read_text().splitlines()))
        assert meta["status"] == "complete" and meta["reporting"]["documents"] == args.limit
        keys = [(r["doc_id"], r["turn_id"], r["fingerprint"]) for r in turns]
        if paired is None:
            paired = keys
        assert keys == paired and len(set(keys)) == len(keys)
        if not multi:
            assert all(r["turn_id"] == 1 for r in turns)
        else:
            assert any(r["turn_id"] > 1 for r in turns)
        loads = [(r["new_pages"], r["h2d_bytes"] if gpu else None) for r in turns]
        if name == "reuse_local_ema":
            anchor = loads
        if name.startswith("rank_"):
            assert anchor == loads
        for group, rows in [("all", turns)] + (
            [("followups", [r for r in turns if r["turn_id"] > 1])] if multi else []
        ):
            if gpu:
                assert all(r["task_score"] is not None for r in rows)
            result.append(
                dict(
                    dataset=args.dataset,
                    task=args.input.stem,
                    method=name,
                    backend=e["backend"],
                    history=args.history,
                    mode=args.mode,
                    subset=group,
                    turns=len(rows),
                    metric=turns[0]["task_metric"],
                    task_score_100=100 * mean(r["task_score"] for r in rows) if gpu else "",
                    mib=mean(r["h2d_bytes"] for r in rows) / 1048576 if gpu else "",
                    mean_pages=mean(len(r["page_ids"]) for r in rows),
                    truncated=meta["reporting"].get("truncated_documents"),
                    sample_sha256=meta["sample_sha256"],
                )
            )
        print(name, len(turns), "rows verified", flush=True)
    with (args.out / "scores.csv").open("x", newline="") as f:
        w = csv.DictWriter(f, fieldnames=result[0])
        w.writeheader()
        w.writerows(result)
    info.update(status="complete", sample_sha256=meta["sample_sha256"])
    log.write_text(json.dumps(info, indent=2))


if __name__ == "__main__":
    main()
