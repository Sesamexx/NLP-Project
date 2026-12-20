"""Independent checks for the baseline, the backend trace and mock generation."""

import io
import json
import tempfile
import unittest
from contextlib import redirect_stderr
from pathlib import Path
from unittest.mock import patch

from trajkv.cache.reference import ReferenceBackend
from trajkv.contracts import Document, Turn, TurnView
from trajkv.pages import page_budget, validate
from trajkv.data.quac import QuAC
from trajkv.run import BACKENDS, DATASETS, parse, run
from trajkv.selection.registry import SELECTORS, layout_for


class Offline(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)

    def execute(self, name, *args):
        target = self.root / name
        run(parse(["--out", str(target), *args]))
        meta = json.loads((target / "run.json").read_bytes())
        self.assertEqual(meta["status"], "complete")
        return [json.loads(s) for s in (target / "turns.jsonl").read_bytes().splitlines()]

    def test_window_budgets(self):
        for name in ("sliding_window", "sink_window"):
            selector = SELECTORS[name](name)
            for n in (1, 2, 3, 32, 128):
                layout = layout_for(name, n * 4 - 1, 4)
                selector.reset(Document("x", tuple(range(layout.length)), ("",) * n), layout)
                for k in sorted({len(layout.fixed), n, max(2, n // 8)}):
                    if k > n:
                        continue
                    pages = selector.select(TurnView(Turn(1, "q"), (), ()), k).page_ids
                    expected = tuple(range(n - k, n))
                    if name == "sink_window":
                        expected = (0,) + expected[1:]
                    self.assertEqual(pages, expected)
                    validate(layout, pages, k)
        self.assertEqual(page_budget(layout_for("sliding_window", 32, 4), 0.125), 1)
        with self.assertRaises(ValueError):
            page_budget(layout_for("ema", 32, 4), 0.125)

    def test_window_modes(self):
        for name, pages in (("sliding_window", [28, 29, 30, 31]), ("sink_window", [0, 29, 30, 31])):
            selection = self.execute(name, "--selector", name)
            trace = str(self.root / name / "turns.jsonl")
            replay = self.execute(name + "-r", "--mode", "replay", "--trace", trace)
            answers = self.execute(name + "-g", "--mode", "generate", "--mock", "--selector", name)
            for group in (selection, replay, answers):
                self.assertEqual(len(group), 6)
                self.assertTrue(all(r["page_ids"] == pages for r in group))
                self.assertEqual([r["new_pages"] for r in group], [None, 0, 0] * 2)
            self.assertEqual(replay[-1]["physical_length"], 17)
            self.assertEqual(answers[-1]["next_position"], 129)
            self.assertEqual(answers[0]["answer"], "unknown")

    def test_backend_fixture_needs_no_selector(self):
        with patch("trajkv.selection.basic.BasicSelector.reset", side_effect=AssertionError):
            rows = self.execute("cache", "--mode", "replay", "--trace", "fixtures/trace.jsonl")
        expected = json.loads(Path("fixtures/expected.json").read_bytes())
        for row, item in zip(rows, expected, strict=True):
            self.assertEqual({k: row[k] for k in item}, item)
            self.assertIsNone(row["answer"])

    def test_mock_end_to_end(self):
        prompts = []
        from trajkv.model.mock import MockEngine

        generate = MockEngine.generate

        def observe(engine, cache, prompt):
            prompts.append(prompt)
            return generate(engine, cache, prompt)

        with patch.object(MockEngine, "generate", observe):
            rows = self.execute(
                "mock", "--mode", "generate", "--mock", "--history-mode", "generated"
            )
        self.assertEqual(rows[0]["answer"], "orchid has color pale")
        self.assertAlmostEqual(rows[0]["f1"], 1 / 3)
        self.assertEqual(prompts[1].history, (("orchid color", rows[0]["answer"]),))
        self.assertEqual(prompts[3].history, ())
        self.assertIsNone(rows[-1]["f1"])
        for row in rows:
            self.assertTrue(row["mock"])
            for key in ("generated_tokens", "h2d_bytes", "full_logit_max_abs"):
                self.assertIsNone(row[key])
            self.assertTrue(all(v is None for k, v in row.items() if k.endswith("_ms")))
        meta = json.loads((self.root / "mock/run.json").read_bytes())
        summary = json.loads((self.root / "mock/summary.json").read_bytes())
        self.assertEqual(meta["kv"], "fake")
        self.assertTrue(meta["config"]["mock"] and summary["mock"])
        self.assertEqual(summary["all"]["f1_n"], 5)
        self.assertEqual(summary["followups"]["turns"], 4)

    def test_mock_detects_corrupt_backend(self):
        class Broken(ReferenceBackend):
            def materialize(self, page_ids):
                cache = super().materialize(page_ids)
                cache.past_key_values[0].pop()
                return cache

        with patch.dict(BACKENDS, broken=Broken), self.assertRaisesRegex(ValueError, "KV mismatch"):
            self.execute("bad", "--mode", "generate", "--mock", "--backend", "broken")

    def test_no_implicit_mock_or_fake_verification(self):
        for args in (
            ["--mock"],
            ["--mode", "generate"],
            ["--mode", "generate", "--mock", "--verify"],
        ):
            with redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
                parse(["--out", "unused", *args])
        cfg = parse(["--config", "configs/quac.json", "--mode", "generate", "--out", "unused"])
        self.assertFalse(cfg.mock)

    def test_new_qwen_adapter_needs_no_runner_edit(self):
        class NewAdapter(QuAC):
            pass

        args = ["--config", "configs/quac.json", "--mode", "generate", "--out", "unused"]
        with patch.dict(DATASETS, extra=NewAdapter):
            cfg = parse([*args, "--dataset", "extra"])
        self.assertEqual(cfg.dataset, "extra")
