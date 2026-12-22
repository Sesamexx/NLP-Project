"""Page lifetime, exact KV values, and real transfer accounting."""

import importlib.util
import io
import tempfile
import unittest
from contextlib import redirect_stderr
from pathlib import Path

from trajkv.cache.reference import check_view, fake_prefill
from trajkv.cache.two_tier import TwoTierBackend
from trajkv.contracts import Document, PageLayout, PrefillResult
from trajkv.run import parse, run


class TwoTier(unittest.TestCase):
    def test_simulated_page_lifetime(self):
        layout = PageLayout(19, 4)
        source = fake_prefill(Document("test", tuple(range(19)), ("p",) * 5), prefix=2)
        backend = TwoTierBackend()
        backend.load(source, layout)
        for pages in ((0, 2, 4), (0, 3, 4), (0, 2, 4), (0, 2, 4), tuple(range(5))):
            retained = {p: v for p, v in backend.hot.items() if p in pages}
            view = backend.materialize(pages)
            check_view(view, source, layout, pages)
            self.assertEqual(set(backend.hot), set(pages))
            self.assertIsNone(view.h2d_bytes)
            for p, block in retained.items():
                self.assertIs(backend.hot[p], block)
            view.past_key_values[0].append(None)
        old_prefix = backend.prefix
        backend.load(source, layout)
        self.assertFalse(backend.hot)
        self.assertIsNone(backend.prefix)
        backend.materialize((0, 2, 4))
        self.assertIsNot(backend.prefix, old_prefix)
        backend.close()
        self.assertFalse(backend.hot)
        self.assertIsNone(backend.source)
        with self.assertRaises(RuntimeError):
            backend.materialize((0, 2, 4))

    def test_runner_replay_and_mock(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for mode, extra in (
                ("replay", ["--trace", "fixtures/trace.jsonl"]),
                ("generate", ["--mock", "--history-mode", "generated"]),
            ):
                summary = run(parse([
                    "--out", str(root / mode), "--mode", mode, "--backend", "two_tier", *extra
                ]))
                self.assertEqual(summary["reporting"]["turns"], 6)
                self.assertEqual(summary["reporting"]["backend"], "two_tier")
                self.assertIsNone(summary["all"]["h2d_bytes"])

    def test_benchmark_requires_real_cuda(self):
        base = ["--out", "unused", "--benchmark"]
        for args in (
            [],
            ["--mode", "replay", "--trace", "fixtures/trace.jsonl"],
            ["--mode", "generate", "--mock"],
            ["--config", "configs/quac.json", "--mode", "generate", "--device", "cpu"],
            ["--config", "configs/quac.json", "--mode", "generate", "--device", "cuda", "--verify"],
        ):
            with redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
                parse([*base, *args])
        cfg = parse([
            *base, "--config", "configs/quac.json", "--mode", "replay", "--real",
            "--device", "cuda", "--trace", "unused.jsonl"
        ])
        self.assertTrue(cfg.benchmark)


@unittest.skipUnless(
    importlib.util.find_spec("torch") and importlib.util.find_spec("transformers"),
    "Optional model dependencies unavailable",
)
class TensorTwoTier(unittest.TestCase):
    def exercise(self, device):
        import torch
        import weakref
        from transformers import DynamicCache

        layout = PageLayout(19, 4)
        # BF16 exact integer tags, unique across layers, K/V, heads and positions.
        tensors = [
            tuple((torch.arange(42).reshape(1, 2, 21, 1) + i * 42).bfloat16()
                  for i in (layer * 2, layer * 2 + 1))
            for layer in range(2)
        ]
        source = PrefillResult(
            DynamicCache((k.to(device), v.to(device)) for k, v in tensors), 2, 19
        )
        original = PrefillResult(DynamicCache(iter(tensors)), 2, 19)
        old_gpu = weakref.ref(source.source.layers[0].keys)
        backend = TwoTierBackend()
        backend.load(source, layout)
        self.assertEqual(source.source.layers[0].keys.device.type, "cpu")
        if device == "cuda":
            self.assertIsNone(old_gpu())
        for pages, new_tokens in (
            ((0, 2, 4), 13), ((0, 3, 4), 4), ((0, 2, 4), 4), ((0, 2, 4), 0)
        ):
            view = backend.materialize(pages)
            check_view(view, original, layout, pages)
            self.assertEqual(view.past_key_values.get_seq_length(), 13)
            self.assertEqual(view.next_position, 21)
            self.assertEqual(view.past_key_values.layers[0].keys.device.type, device)
            self.assertEqual(view.h2d_bytes, new_tokens * 2 * 2 * 2 * 2 if device == "cuda" else None)
            # In-place modification must not affect subsequently materialized views.
            view.past_key_values.layers[0].keys.zero_()
            del view
        backend.close()

    def test_cpu(self):
        self.exercise("cpu")

    def test_cuda(self):
        import torch

        if not torch.cuda.is_available():
            self.skipTest("CUDA unavailable")
        self.exercise("cuda")
