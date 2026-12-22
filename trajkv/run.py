"""Single entry point for page selection, backend replay and question answering."""

import argparse
import hashlib
import json
import platform
import subprocess
import time
import uuid
from contextlib import nullcontext
from dataclasses import replace
from importlib.metadata import PackageNotFoundError, version
from itertools import islice
from pathlib import Path
from statistics import mean

from .cache.reference import check_view, fake_prefill
from .cache.registry import BACKENDS
from .contracts import Labels, Prompt, TurnView
from .data.registry import DATASETS
from .eval.metrics import evaluate
from .eval.oracle import DIAGNOSTICS, intervene
from .pages import evidence, page_budget, validate
from .selection.registry import SELECTORS as POLICIES
from .selection.registry import layout_for

MODES = ("selection", "replay", "generate")
SELECTORS = {**POLICIES, **dict.fromkeys(DIAGNOSTICS, POLICIES["current"])}


def uses_real_kv(cfg):
    return cfg.real or (cfg.mode == "generate" and not cfg.mock)


def uses_qwen_tokens(cfg):
    return getattr(DATASETS[cfg.dataset], "uses_qwen_tokens", False) is True


def parse(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--config", default="configs/smoke.json")
    p.add_argument("--out", required=True, help="New run directory")
    p.add_argument("--mode", default="selection", choices=MODES)
    p.add_argument("--selector", choices=SELECTORS)
    p.add_argument("--backend", choices=BACKENDS, default="reference")
    p.add_argument("--dataset", choices=DATASETS)
    p.add_argument("--input")
    p.add_argument("--model", default="model")
    p.add_argument("--device", choices=("cpu", "cuda"), default="cpu")
    p.add_argument("--history-mode", choices=("reference", "generated"), default="reference")
    p.add_argument("--trace", help="Source turns.jsonl for replay")
    p.add_argument("--title-visible", action=argparse.BooleanOptionalAction, default=False)
    p.add_argument("--real", action="store_true", help="Replay with real model KV")
    p.add_argument(
        "--mock", action="store_true", help="Generate with synthetic KV and a page reader, no LLM"
    )
    p.add_argument(
        "--verify", action="store_true", help="Check full logits and selected KV during generation"
    )
    p.add_argument(
        "--benchmark", action="store_true", help="Warm up and measure real CUDA KV without checks"
    )
    p.add_argument("--budget", type=float, default=0.125)
    for key, value in [
        ("page-size", 64),
        ("seed", 107),
        ("length", 8192),
        ("threads", 8),
        ("limit", 0),
        ("max-new-tokens", 24),
    ]:
        p.add_argument("--" + key, type=int, default=value)
    name = p.parse_known_args(argv)[0].config
    defaults = json.loads(Path(name).read_bytes())
    allowed = {a.dest for a in p._actions} - {"config", "help", "out"}
    if set(defaults) - allowed:
        p.error("Unknown or reserved config key")
    p.set_defaults(**defaults)
    cfg = p.parse_args(argv)
    for action in p._actions:
        if action.choices and getattr(cfg, action.dest) not in action.choices:
            p.error("Invalid " + action.dest)
    if (
        type(cfg.title_visible) is not bool
        or type(cfg.mock) is not bool
        or type(cfg.benchmark) is not bool
        or not cfg.input
        or cfg.limit < 0
        or min(cfg.page_size, cfg.max_new_tokens, cfg.threads, cfg.length) < 1
    ):
        p.error("Invalid input, limit or size")
    if (cfg.mode == "replay") != bool(cfg.trace) or cfg.real and not cfg.trace:
        p.error("Replay requires --trace. Only replay accepts --real and --trace")
    if cfg.mode != "generate" and (
        cfg.verify or (not cfg.trace and cfg.history_mode == "generated")
    ):
        p.error("Use generate for --verify or generated history")
    if cfg.mock and (cfg.mode != "generate" or cfg.verify or cfg.device != "cpu"):
        p.error("--mock requires CPU generate without --verify; fake KV is always checked")
    if uses_real_kv(cfg) and not uses_qwen_tokens(cfg):
        p.error("Real KV requires an adapter with Qwen token IDs")
    if cfg.benchmark and (not uses_real_kv(cfg) or cfg.device != "cuda" or cfg.verify):
        p.error("--benchmark requires real CUDA replay or generation without --verify")
    return cfg


def encode(obj):
    return json.dumps(obj, sort_keys=True, ensure_ascii=True, allow_nan=False)


def write(path, obj):
    path.write_text(
        json.dumps(obj, indent=2, ensure_ascii=True, allow_nan=False) + "\n", encoding="ascii"
    )


def digest(path):
    with Path(path).open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def reporting_scope(cfg, kv):
    """Record what ran and which measurements the configuration supports."""
    limits = []
    if cfg.dataset == "tiny":
        limits.append("Synthetic test data.")
    if cfg.limit:
        limits.append(f"Capped at {cfg.limit} document(s).")
    if cfg.mode == "selection":
        limits.append("Page selection only. No model, KV transfer or answers.")
    if cfg.mode == "replay":
        limits.append("Recorded pages only. No answer generation.")
    if kv == "fake":
        limits.append("Simulated KV. No hardware performance claims.")
    if cfg.mock:
        limits.append("Mock answers. F1 tests the scoring pipeline only.")
    if cfg.selector in DIAGNOSTICS:
        limits.append("Uses gold evidence for selection. Diagnostic only.")
    if cfg.verify or (kv == "real" and cfg.mode == "replay" and not cfg.benchmark):
        limits.append("Verification run. Measure performance separately.")
    if cfg.benchmark:
        limits.append("One unrecorded warmup. KV checks disabled for timing.")
    if kv == "real" and cfg.backend == "reference":
        limits.append("Full source KV retained. No two-tier offload or memory savings measured.")
    return {
        "limitations": limits,
        "dataset": cfg.dataset,
        "document_limit": cfg.limit or None,
        "mode": cfg.mode,
        "selector": cfg.selector,
        "kv": kv,
        "backend": cfg.backend if kv else None,
        "mock_answers": cfg.mock,
        "documents": None,
        "turns": None,
    }


def metadata(cfg, run_id, real):
    try:
        head = subprocess.check_output(
            ["git", "rev-parse", "--verify", "HEAD"], stderr=subprocess.DEVNULL, text=True
        ).strip()
    except (OSError, subprocess.CalledProcessError):
        head = None
    libs = {}
    for name in ("torch", "transformers", "tokenizers", "safetensors"):
        try:
            libs[name] = version(name)
        except PackageNotFoundError:
            pass
    device = platform.processor() or platform.machine()
    if real and cfg.device == "cuda":
        import torch

        device = torch.cuda.get_device_name()
    hashes = {"input": digest(cfg.input)}
    if cfg.trace:
        hashes["trace"] = digest(cfg.trace)
    if uses_qwen_tokens(cfg):
        hashes["tokenizer"] = digest(Path(cfg.model) / "tokenizer.json")
        if real:
            hashes["model_index"] = digest(Path(cfg.model) / "model.safetensors.index.json")
    kv = "real" if real else ("fake" if cfg.trace or cfg.mock else None)
    return {
        "schema_version": 2,
        "run_id": run_id,
        "status": "running",
        "reporting": reporting_scope(cfg, kv),
        "config": vars(cfg),
        "git_commit": head,
        "python": platform.python_version(),
        "packages": libs,
        "device": device,
        "sha256": hashes,
        "kv": kv,
        "expected_revision": "70d244cc86ccca08cf5af4e1e306ecf908b1ad5e"
        if uses_qwen_tokens(cfg)
        else None,
    }


def aggregate(rows):
    result = {"turns": len(rows)}
    for key in (
        "hit",
        "recall",
        "new_pages",
        "f1",
        "select_ms",
        "gather_ms",
        "ttft_ms",
        "h2d_bytes",
    ):
        values = [r[key] for r in rows if r[key] is not None]
        result[key] = mean(values) if values else None
        result[key + "_n"] = len(values)
    return result


def select(policy, cfg, layout, turn, history, previous, labels, k):
    visible = turn if cfg.title_visible else replace(turn, title=None)
    pick = policy.select(TurnView(visible, tuple(history), previous), k)
    if cfg.selector in DIAGNOSTICS:
        pick = intervene(
            cfg.selector, layout, pick, evidence(layout, labels.gold_spans), cfg.seed + turn.turn_id
        )
    return pick.page_ids


def replay_rows(cfg):
    with Path(cfg.trace).open(encoding="utf8") as f:
        for line in f:
            yield json.loads(line)


def warmup(engine, backend, doc, layout, pages, prompt, generate):
    source = engine.prefill(doc)
    try:
        backend.load(source, layout)
        cache = backend.materialize(pages)
        if generate:
            engine.generate(cache, prompt)
    finally:
        backend.close()


def run(cfg):
    trace = iter(replay_rows(cfg)) if cfg.trace else None
    provenance = None
    if trace is not None:
        with Path(cfg.trace).open(encoding="utf8") as f:
            first = json.loads(f.readline())
        for field in ("selector", "budget", "title_visible", "history_mode"):
            setattr(cfg, field, first[field])
        provenance = first["run_id"]
        if (
            cfg.selector not in SELECTORS
            or cfg.history_mode not in ("reference", "generated")
            or not provenance
        ):
            raise ValueError("Invalid trace metadata")
    if cfg.selector == "full":
        cfg.budget = 1.0
    real = uses_real_kv(cfg)
    out = Path(cfg.out)
    out.mkdir(parents=True, exist_ok=False)
    run_id = uuid.uuid4().hex
    meta = metadata(cfg, run_id, real)
    meta["source_run_id"] = provenance
    write(out / "run.json", meta)
    dataset = DATASETS[cfg.dataset](cfg)
    engine = None
    clock = time.perf_counter
    if cfg.mock:
        from .model.mock import MockEngine

        engine = MockEngine(cfg.page_size, cfg.max_new_tokens)
    elif real:
        from .model.qwen import Qwen, now

        engine = Qwen(cfg.model, cfg.device, cfg.max_new_tokens, cfg.threads)

        def clock():
            return now(cfg.device)

    rows = []
    seen = set()
    cuda = None
    stats_file = nullcontext(None)
    if cfg.benchmark:
        import torch

        cuda = torch.cuda
        stats_file = (out / "cache_stats.jsonl").open("x", encoding="ascii")
    with (out / "turns.jsonl").open("x", encoding="ascii") as f, stats_file as stats:
        for episode in islice(dataset.episodes(), cfg.limit or None):
            doc = episode.document
            if doc.doc_id in seen:
                raise ValueError("Duplicate document")
            seen.add(doc.doc_id)
            layout = layout_for(cfg.selector, len(doc.token_ids), cfg.page_size)
            k = layout.n_pages if cfg.selector == "full" else page_budget(layout, cfg.budget)
            fingerprint = hashlib.sha256(
                encode(
                    [
                        doc.token_ids,
                        doc.page_texts,
                        cfg.page_size,
                        [(t.turn_id, t.question, t.title) for t in episode.turns],
                    ]
                ).encode()
            ).hexdigest()
            if trace is None:
                policy = SELECTORS[cfg.selector](
                    "current" if cfg.selector in DIAGNOSTICS else cfg.selector
                )
                policy.reset(doc, layout)
            previous = ()
            history = []
            backend = None
            prefill_ms = None
            diff = None
            doc_stats = {}
            if cfg.mode != "selection":
                backend = BACKENDS[cfg.backend]()
                if cuda and len(seen) == 1:
                    turn = episode.turns[0]
                    if trace is None:
                        pages = select(
                            policy, cfg, layout, turn, (), (), episode.labels.get(1, Labels()), k
                        )
                        policy.reset(doc, layout)
                    else:
                        pages = tuple(first["page_ids"])
                    validate(layout, pages, k)
                    warmup(
                        engine, backend, doc, layout, pages, Prompt(turn, ()),
                        cfg.mode == "generate",
                    )
                    clock()
                if cuda:
                    doc_stats["baseline_cuda_bytes"] = cuda.memory_allocated()
                    cuda.reset_peak_memory_stats()
                start = clock()
                source = engine.prefill(doc) if engine is not None else fake_prefill(doc)
                if real:
                    prefill_ms = (clock() - start) * 1000
                if cuda:
                    doc_stats["prefill_peak_cuda_bytes"] = cuda.max_memory_allocated()
                    cuda.reset_peak_memory_stats()
                    start = clock()
                backend.load(source, layout)
                if cuda:
                    doc_stats.update(
                        load_ms=(clock() - start) * 1000,
                        load_peak_cuda_bytes=cuda.max_memory_allocated(),
                        loaded_cuda_bytes=cuda.memory_allocated(),
                    )
            try:
                for index, turn in enumerate(episode.turns, 1):
                    if turn.turn_id != index:
                        raise ValueError("Turn IDs must start at one and increase by one")
                    labels = episode.labels.get(index, Labels())
                    common = {
                        "doc_id": doc.doc_id,
                        "turn_id": index,
                        "selector": cfg.selector,
                        "k": k,
                        "budget": 1.0 if cfg.selector == "full" else cfg.budget,
                        "history_mode": cfg.history_mode,
                        "title_visible": cfg.title_visible,
                        "fingerprint": fingerprint,
                        "page_size": cfg.page_size,
                        "n_pages": layout.n_pages,
                    }
                    select_ms = gather_ms = h2d = physical = position = None
                    gen = None
                    if trace is None:
                        start = clock()
                        pages = select(policy, cfg, layout, turn, history, previous, labels, k)
                        select_ms = (clock() - start) * 1000
                    else:
                        row = next(trace, None)
                        if (
                            not row
                            or row.get("run_id") != provenance
                            or any(row.get(a) != b for a, b in common.items())
                        ):
                            raise ValueError("Missing, mixed or misaligned trace row")
                        pages = tuple(row["page_ids"])
                    validate(layout, pages, k)
                    prompt = Prompt(turn, tuple(history))
                    if backend:
                        if cfg.verify and index == 1:
                            all_pages = tuple(range(layout.n_pages))
                            full = backend.materialize(all_pages)
                            check_view(full, source, layout, all_pages)
                            diff = engine.verify_full(source, full, prompt)
                            del full
                            if cfg.backend == "two_tier":
                                backend.clear_hot()
                        if cuda:
                            cuda.reset_peak_memory_stats()
                        start = clock()
                        cache = backend.materialize(pages)
                        gather_ms = (clock() - start) * 1000
                        if cuda:
                            gather_peak = cuda.max_memory_allocated()
                            materialized = cuda.memory_allocated()
                        if cfg.mock or cfg.verify or (trace is not None and not cfg.benchmark):
                            check_view(cache, source, layout, pages)
                        h2d, physical, position = (
                            cache.h2d_bytes,
                            cache.physical_length,
                            cache.next_position,
                        )
                        if cfg.mode == "generate":
                            gen = engine.generate(cache, prompt)
                        del cache
                        if cuda:
                            clock()
                            cache_stats = dict(
                                run_id=run_id,
                                doc_id=doc.doc_id,
                                turn_id=index,
                                **(doc_stats if index == 1 else {}),
                                gather_peak_cuda_bytes=gather_peak,
                                materialized_cuda_bytes=materialized,
                                turn_peak_cuda_bytes=cuda.max_memory_allocated(),
                                resident_cuda_bytes=cuda.memory_allocated(),
                            )
                            stats.write(encode(cache_stats) + "\n")
                            stats.flush()
                    answer = gen.answer if gen else None
                    metrics = evaluate(layout, pages, previous, labels, answer)
                    result = dict(
                        **common,
                        **metrics,
                        run_id=run_id,
                        mode=cfg.mode,
                        backend=cfg.backend if backend else None,
                        page_ids=pages,
                        answer=answer,
                        generated_tokens=gen.generated_tokens if gen else None,
                        select_ms=select_ms,
                        gather_ms=gather_ms,
                        h2d_bytes=h2d,
                        physical_length=physical,
                        next_position=position,
                        prefill_ms=prefill_ms if index == 1 else None,
                        full_logit_max_abs=diff if index == 1 else None,
                        first_token_ms=gen.first_token_ms if gen else None,
                        ttft_ms=(
                            select_ms + gather_ms + gen.first_token_ms if real and gen else None
                        ),
                    )
                    if cfg.mock:
                        result.update(mock=True, select_ms=None, gather_ms=None, h2d_bytes=None)
                    f.write(encode(result) + "\n")
                    f.flush()
                    rows.append(result)
                    previous = pages
                    if trace is None:
                        prior = (
                            answer
                            if cfg.history_mode == "generated"
                            else next(iter(labels.references), "")
                        )
                        history.append((turn.question, prior))
            finally:
                if backend:
                    backend.close()
                    del source
    if not rows or (trace is not None and next(trace, None) is not None):
        raise ValueError("Empty dataset or excess trace rows")
    meta["reporting"].update(documents=len(seen), turns=len(rows))
    summary = {
        "reporting": meta["reporting"],
        "all": aggregate(rows),
        "followups": aggregate([r for r in rows if r["turn_id"] > 1]),
    }
    if cfg.mock:
        summary["mock"] = True
    write(out / "summary.json", summary)
    meta["status"] = "complete"
    write(out / "run.json", meta)
    return summary


if __name__ == "__main__":
    print(json.dumps(run(parse()), ensure_ascii=True, allow_nan=False))
