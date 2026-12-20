"""Run from the project root with python -S -m unittest discover -s tests."""

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from trajkv.cache.reference import ReferenceBackend, check_view, fake_prefill
from trajkv.contracts import Document, Labels, PageLayout, Selection, TurnView
from trajkv.data.tiny import Tiny
from trajkv.eval.metrics import evaluate
from trajkv.eval.oracle import intervene
from trajkv.pages import evidence, indices, page_budget, validate
from trajkv.run import parse, run
from trajkv.selection.basic import METHODS, BasicSelector


def read(path):
    return [json.loads(line) for line in path.read_text(encoding="ascii").splitlines()]


class Contracts(unittest.TestCase):
    def test_budget(self):
        layout = PageLayout(8192, 64)
        self.assertEqual(page_budget(layout, 0.125), 16)
        self.assertEqual(page_budget(PageLayout(5, 8), 1), 1)
        for f in (-1, 0, 0.01, 1.1):
            with self.assertRaises(ValueError):
                page_budget(layout, f)
        for bad in [(0, 127, 127), (0, 2, 3), (0, 127, 2), (0, 128, 127), (0, True, 127), (0, 127)]:
            with self.assertRaises(ValueError):
                validate(layout, bad, 3)

    def test_fake_kv(self):
        doc = Document("test", tuple(range(19)), ("p",) * 5)
        layout = PageLayout(19, 4)
        source = fake_prefill(doc, 2)
        backend = ReferenceBackend()
        backend.load(source, layout)
        a, b = (0, 2, 4), (0, 3, 4)
        self.assertEqual(indices(layout, a, 2), [0, 1, 2, 3, 4, 5, 10, 11, 12, 13, 18, 19, 20])
        for pages in (a, b, a, tuple(range(5))):
            view = backend.materialize(pages)
            check_view(view, source, layout, pages)
            self.assertEqual(view.next_position, 21)
            view.past_key_values[0].append(None)
            with self.assertRaises(ValueError):
                check_view(view, source, layout, pages)
        backend.close()
        self.assertIsNone(backend.source)

    def test_spans_and_metrics(self):
        layout = PageLayout(16, 4)
        self.assertEqual(evidence(layout, [(0, 4), (7, 9)]), {0, 1, 2})
        with self.assertRaises(ValueError):
            evidence(layout, [(0, 17)])
        result = evaluate(layout, (0, 2, 3), (), Labels(("red", "The BLUE!"), ((7, 9),)), "blue")
        self.assertEqual(result, {"hit": 0, "recall": 0.5, "new_pages": None, "f1": 1})
        self.assertTrue(all(v is None for v in evaluate(layout, (0, 3), (), Labels()).values()))

    def test_diagnostic_controls(self):
        layout = PageLayout(40, 4)
        base = Selection((0, 1, 2, 3, 9), tuple(range(10, 0, -1)))
        gold = {3, 5, 6}
        oracle, sham, drop = [
            set(intervene(name, layout, base, gold, 107).page_ids)
            for name in ("oracle", "sham", "drop_gold")
        ]
        self.assertEqual(oracle, {0, 3, 5, 6, 9})
        self.assertEqual(sham & set(base.page_ids), {0, 3, 9})
        self.assertEqual(sham & gold, {3})
        self.assertEqual(len(sham), 5)
        self.assertFalse(drop & gold)
        for name, g in [("oracle", set(range(6))), ("drop_gold", {0}), ("sham", None)]:
            with self.assertRaises(ValueError):
                intervene(name, layout, base, g, 1)

    def test_reset(self):
        e = next(Tiny(parse(["--out", "unused"])).episodes())
        layout = PageLayout(len(e.document.token_ids), 4)
        for name in METHODS:
            s = BasicSelector(name)
            k = layout.n_pages if name == "full" else 4
            s.reset(e.document, layout)
            first = s.select(TurnView(e.turns[0], (), ()), k)
            s.select(TurnView(e.turns[1], (), first.page_ids), k)
            s.reset(e.document, layout)
            self.assertEqual(first, s.select(TurnView(e.turns[0], (), ()), k))


class Pipeline(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)

    def execute(self, name, *opts):
        dest = self.root / name
        run(parse(["--out", str(dest), *opts]))
        self.assertEqual(json.loads((dest / "run.json").read_bytes())["status"], "complete")
        return read(dest / "turns.jsonl")

    def test_replay(self):
        rows = self.execute("select")
        expected = json.loads(Path("fixtures/expected.json").read_bytes())
        with patch("trajkv.selection.basic.BasicSelector.select", side_effect=AssertionError):
            replay = self.execute(
                "replay", "--mode", "replay", "--trace", str(self.root / "select/turns.jsonl")
            )
        for a, b, c in zip(rows, replay, expected, strict=True):
            for k, v in c.items():
                self.assertEqual(a[k], v)
                self.assertEqual(b[k], v)
            self.assertIsNone(b["answer"])
            self.assertIsNone(b["select_ms"])
            self.assertIsNone(a["gather_ms"])
        self.assertEqual(replay[-1]["physical_length"], 17)
        with self.assertRaises(FileExistsError):
            self.execute("select")

    def test_invalid_trace(self):
        rows = self.execute("select")
        path = self.root / "bad.jsonl"
        for i, bad in enumerate(
            [
                rows[1:],
                rows[:-1],
                rows + rows[:1],
                [dict(rows[0], page_ids=[0] * 4), *rows[1:]],
                [dict(rows[0], fingerprint="changed"), *rows[1:]],
            ]
        ):
            path.write_text("".join(json.dumps(r) + "\n" for r in bad), encoding="ascii")
            with self.assertRaises(ValueError):
                self.execute(str(i), "--mode", "replay", "--trace", str(path))

    def test_hidden_inputs(self):
        data = read(Path("fixtures/tiny.jsonl"))[0]
        data["title"] = "lily"
        data["turns"][0].update(references=["unrelated"], span=[0, 1])
        data["turns"][1]["question"] = "unrelated"
        modified = self.root / "changed.jsonl"
        modified.write_text(json.dumps(data), encoding="ascii")
        for name in METHODS:
            base = self.execute(name, "--selector", name)[0]
            changed = self.execute(name + "-changed", "--selector", name, "--input", str(modified))[
                0
            ]
            self.assertEqual(base["page_ids"], changed["page_ids"])
            if name == "full":
                self.assertEqual(base["k"], 32)

    def test_oracle(self):
        rows = self.execute("oracle", "--selector", "oracle", "--limit", "1")
        self.assertEqual([r["hit"] for r in rows], [1, 1, 1])
        self.assertEqual(rows[0]["page_ids"], [0, 6, 7, 31])
