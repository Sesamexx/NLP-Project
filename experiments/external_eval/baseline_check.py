"""Check a full 50-item historical slice against its archived numeric decisions."""

import argparse, json, csv, hashlib
from pathlib import Path
from statistics import mean

root = Path(__file__).resolve().parent


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("out", type=Path)
    a = p.parse_args()
    meta = json.loads((a.out / "protocol.json").read_text())
    task = meta["task"]
    if not (
        meta["status"] == "complete"
        and meta["limit"] == 50
        and meta["skip"] == 0
        and meta["dataset"] == "longbench"
    ):
        raise ValueError("Expected completed 50-example comparison")
    with (root / "archive.csv").open() as f:
        expected = {r["method"]: r for r in csv.DictReader(f) if r["task"] == task}
    if len(expected) != 5:
        raise ValueError("No reference slice")
    for m, r in expected.items():
        if meta["input_sha256"] != r["input_sha256"]:
            raise ValueError("Use the exact same input file")
        items = list(map(json.loads, (a.out / m / "turns.jsonl").read_text().splitlines()))
        if len(items) != 50 or digest(items) != r["pages_sha256"]:
            raise ValueError(f"Sample or selected pages differ for {m}")
        print(task, m, "50 aligned", end=" ")
        if meta["mode"] == "generate":
            v = 100 * mean(t["task_score"] for t in items)
            print(
                f"new {v:.3f}, archive {float(r['qa_f1_100']):.3f}, delta {v - float(r['qa_f1_100']):+.3f}"
            )
        else:
            print("CPU selection only")


def digest(items):
    rows = [(x["doc_id"], x["turn_id"], x["fingerprint"], x["page_ids"]) for x in items]
    return hashlib.sha256(json.dumps(rows, separators=(",", ":")).encode()).hexdigest()


if __name__ == "__main__":
    main()
