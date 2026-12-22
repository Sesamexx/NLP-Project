"""Offline tests for dataset boundaries, task scores and runner output."""

import json
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from trajkv.data.registry import DATASETS
from trajkv.eval.benchmarks import task_score
from trajkv.eval.metrics import f1
from trajkv.run import parse, run


class CharacterTokenizer:
    @staticmethod
    def from_file(path):
        return CharacterTokenizer()

    def encode(self, text, add_special_tokens):
        return SimpleNamespace(ids=list(map(ord, text)))

    def decode(self, ids):
        return "".join(map(chr, ids))


class Benchmarks(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        (self.root / "tokenizer.json").write_text("{}")
        module = SimpleNamespace(Tokenizer=CharacterTokenizer)
        self.enterContext(patch.dict(sys.modules, tokenizers=module))

    def config(self, name, task, row, *args):
        source = self.root / (task + ".jsonl")
        source.write_text(json.dumps(row) + "\n")
        return parse([
            "--config", "configs/quac.json", "--dataset", name, "--input", str(source),
            "--out", str(self.root / "out"), "--page-size", "2", "--length", "5",
            "--model", str(self.root), "--selector", "full", *args,
        ])

    def test_longbench_odd_limit_and_final_page(self):
        data = {"context": "abcdefgh", "input": "which?", "answers": ["g", "h"]}
        cfg = self.config("longbench", "hotpotqa", data)
        adapter = DATASETS[cfg.dataset](cfg)
        episode = next(adapter.episodes())
        self.assertEqual(episode.document.token_ids, tuple(map(ord, "abfgh")))
        self.assertEqual(episode.document.page_texts, ("ab", "fg", "h"))
        self.assertEqual(episode.labels[1].references, ("g", "h"))
        self.assertEqual(adapter.truncated, 1)
        self.assertIsNone(episode.labels[1].gold_spans)

    def test_ruler_query_only(self):
        data = {"context": "secret", "input": "read secret find X", "outputs": ["A", "B"]}
        cfg = self.config("ruler", "validation_4096", data)
        episode = next(DATASETS[cfg.dataset](cfg).episodes())
        self.assertEqual(episode.turns[0].question, "find X")
        self.assertEqual(episode.labels[1].references, ("A", "B"))
        data["input"] = "unseparated"
        cfg = self.config("ruler", "validation_4096", data)
        with self.assertRaisesRegex(ValueError, "jsonl:1: Cannot separate"):
            next(DATASETS[cfg.dataset](cfg).episodes())

    def test_scbench_mock_and_replay(self):
        data = {"context": [1, 2, 3], "multi_turns": [{"input": "max?", "answer": 3}] * 6}
        cfg = self.config("scbench", "scbench_mf", data, "--mode", "generate", "--mock")
        summary = run(cfg)
        self.assertEqual(summary["reporting"]["truncated_documents"], 1)
        self.assertEqual(summary["reporting"]["task_metric"], "number_hit")
        self.assertEqual(summary["all"]["task_score_n"], 5)
        self.assertEqual(summary["followups"]["task_score_n"], 4)
        self.assertIsNone(summary["all"]["recall"])
        self.assertIsNone(summary["all"]["f1"])
        cfg.trace = str(Path(cfg.out) / "turns.jsonl")
        cfg.mock, cfg.mode, cfg.out = False, "replay", str(self.root / "replay")
        self.assertEqual(run(cfg)["all"]["task_score_n"], 0)

    def test_scbench_multiple_targets_in_history(self):
        data = {"input": "doc", "multi_turns": [{"input": "x?", "answer": ["A", "B"]}] * 2}
        cfg = self.config("scbench", "scbench_vt", data, "--mode", "generate", "--mock")
        from trajkv.contracts import Generation

        result = Generation("A", None, None)
        with patch("trajkv.model.mock.MockEngine.generate", return_value=result) as gen:
            self.assertEqual(run(cfg)["all"]["task_score"], 0.5)
            self.assertEqual(gen.call_args.args[1].history, (("x?", "A, B"),))

    def test_metrics(self):
        suffix = " has an elder brother, Roger, and a younger sister, Joanna."
        self.assertAlmostEqual(f1("He" + suffix, "Fry" + suffix), 8 / 9)
        self.assertEqual(task_score("qa_f1", "The Fox!\nDetails", ("dog", "fox")), 1)
        self.assertEqual(task_score("answer_recall", "A and C", ("a", "b")), 0.5)
        self.assertEqual(task_score("value_hit", "key: ABC", ('"abc"',)), 1)
        self.assertEqual(task_score("number_hit", "142", ("42",)), 0)
        self.assertEqual(task_score("number_hit", "answer = 42.", ("42",)), 1)
        self.assertIsNone(task_score("number_hit", None, ("42",)))
        self.assertEqual(task_score("qa_f1", "", ("fox",)), 0)
