"""Reports describe the scope of each run and leave interpretation to the team."""

import json
import tempfile
import unittest
from pathlib import Path

from trajkv.run import parse, reporting_scope, run


class Reporting(unittest.TestCase):
    def test_offline_runs_report_scope_even_without_a_document_limit(self):
        cases = [
            ([], None, "No model"),
            (["--mode", "replay", "--trace", "fixtures/trace.jsonl"], "fake", "No answer"),
            (["--mode", "generate", "--mock"], "fake", "Mock answers"),
        ]
        for args, kv, warning in cases:
            with self.subTest(args=args), tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp) / "out"
                summary = run(parse(["--out", str(root), *args]))
                meta = json.loads((root / "run.json").read_bytes())
                saved = json.loads((root / "summary.json").read_bytes())
                scope = summary["reporting"]
                self.assertEqual(meta["status"], "complete")
                self.assertEqual(meta["schema_version"], 2)
                self.assertEqual(scope, meta["reporting"])
                self.assertEqual(scope, saved["reporting"])
                self.assertNotIn("submission", scope)
                self.assertNotIn("review", scope)
                self.assertEqual((scope["documents"], scope["turns"]), (2, 6))
                self.assertEqual(scope["kv"], kv)
                self.assertIsNone(scope["document_limit"])
                self.assertIn("Synthetic", " ".join(scope["limitations"]))
                self.assertIn(warning, " ".join(scope["limitations"]))

    def test_qwen_config_reports_limits_and_measurement_scope(self):
        # Parse only. No real data, weights or GPU are used in these tests.
        opts = ["--config", "configs/quac.json", "--mode", "generate", "--out", "unused"]
        limited = reporting_scope(parse([*opts, "--selector", "full"]), "real")
        self.assertNotIn("submission", limited)
        self.assertEqual(limited["document_limit"], 1)
        self.assertIn("Capped", " ".join(limited["limitations"]))
        unbounded = [*opts, "--limit", "0"]
        scope = reporting_scope(parse(unbounded), "real")
        self.assertNotIn("submission", scope)
        self.assertIsNone(scope["document_limit"])
        self.assertIn("Full source KV", " ".join(scope["limitations"]))
        for extra, expected in (
            (["--verify"], "Verification"),
            (["--selector", "oracle"], "gold evidence"),
            (["--mock"], "Mock answers"),
        ):
            with self.subTest(extra=extra):
                kv = "fake" if "--mock" in extra else "real"
                scope = reporting_scope(parse([*unbounded, *extra]), kv)
                self.assertNotIn("submission", scope)
                self.assertIn(expected, " ".join(scope["limitations"]))
