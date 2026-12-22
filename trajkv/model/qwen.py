"""Qwen3 inference. Only imported by real-cache modes."""

import time
from pathlib import Path

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer, DynamicCache

from ..contracts import Generation, PrefillResult


def now(device):
    if device.startswith("cuda"):
        torch.cuda.synchronize(device)
    return time.perf_counter()


class Qwen:
    def __init__(self, path, device, steps, threads):
        if not Path(path).is_dir():
            raise ValueError("Model directory does not exist")
        self.device = device
        self.steps = steps
        torch.set_num_threads(threads)
        self.tok = AutoTokenizer.from_pretrained(path, local_files_only=True)
        self.model = (
            AutoModelForCausalLM.from_pretrained(
                path, dtype=torch.bfloat16, attn_implementation="sdpa", local_files_only=True
            )
            .eval()
            .to(device)
        )
        eos = self.model.generation_config.eos_token_id
        self.stop = set(eos if isinstance(eos, list) else [eos])
        self.prefix = self.enc(
            "<|im_start|>user\nUse the supplied reference text to answer the final question. Give a short verbatim answer from the text, without explanation.\nReference:\n"
        )

    def enc(self, text):
        return self.tok.encode(text, add_special_tokens=False)

    def ids(self, words):
        return torch.tensor([words], dtype=torch.long, device=self.device)

    @torch.no_grad()
    def prefill(self, doc):
        seq = self.prefix + list(doc.token_ids)
        kv = DynamicCache()
        for b in range(0, len(seq), 1024):
            kv = self.model.model(
                input_ids=self.ids(seq[b : b + 1024]), past_key_values=kv, use_cache=True
            ).past_key_values
        return PrefillResult(kv, len(self.prefix), len(doc.token_ids))

    def prompt(self, p):
        text = "\n\nTopic: " + (p.turn.title or "") + "\n"
        for q, a in p.history:
            text += "Q: " + q + "\nA: " + a + "\n"
        return self.enc(
            text
            + "Q: "
            + p.turn.question
            + "\nA:<|im_end|>\n<|im_start|>assistant\n<think>\n\n</think>\n\n"
        )

    def step(self, kv, x, position):
        pos = torch.arange(position, position + x.size(1), device=self.device)[None, :]
        # DynamicCache uses its physical length for the attention mask.
        return (
            self.model(
                input_ids=x, past_key_values=kv, position_ids=pos, use_cache=True, logits_to_keep=1
            )
            .logits[:, -1]
            .float()
        )

    @torch.no_grad()
    def verify_full(self, source, view, prompt):
        x = self.ids(self.prompt(prompt))

        # Separate wrappers: extending one must not mutate the source.
        def probe(cache, pos):
            kv = DynamicCache(
                (l.keys.to(self.device), l.values.to(self.device)) for l in cache.layers
            )
            return self.step(kv, x, pos)

        a = probe(source.source, source.length + source.prefix_length)
        b = probe(view.past_key_values, view.next_position)
        diff = (a - b).abs().max().item()
        if not torch.equal(a, b):
            raise ValueError(f"Full gather logit mismatch: {diff}")
        return diff

    @torch.no_grad()
    def generate(self, cache, prompt):
        t = now(self.device)
        x = self.ids(self.prompt(prompt))
        pos = cache.next_position
        out = []
        for i in range(self.steps):
            logits = self.step(cache.past_key_values, x, pos)
            pos += x.size(1)
            x = logits.argmax(-1, keepdim=True)
            token = x.item()
            if i == 0:
                first = (now(self.device) - t) * 1000
            if token in self.stop:
                break
            out.append(token)
        return Generation(self.tok.decode(out, skip_special_tokens=True).strip(), len(out), first)
