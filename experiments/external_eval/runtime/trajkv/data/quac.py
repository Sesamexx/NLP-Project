"""QuAC development set adapter. Keep document token IDs exactly as assembled."""

import json
import random
from copy import copy
from dataclasses import replace
from functools import lru_cache
from itertools import islice
from pathlib import Path

from ..contracts import Document, Episode, Labels, Turn


class QuAC:
    uses_qwen_tokens = True

    def __init__(self, cfg):
        from tokenizers import Tokenizer

        self.cfg = cfg
        self.tok = Tokenizer.from_file(str(Path(cfg.model) / "tokenizer.json"))
        self.data = json.loads(Path(cfg.input).read_bytes())["data"]
        self.section = lru_cache(maxsize=1024)(self._section)

    def title(self, i):
        d = self.data[i]
        return d["title"] + " | " + d["section_title"]

    def _section(self, i):
        p = self.data[i]["paragraphs"][0]
        s = "\n\n### " + self.title(i) + "\n"
        enc = self.tok.encode(s + p["context"].removesuffix(" CANNOTANSWER"))
        return enc.ids, enc.offsets, len(s)

    def eligible(self, i):
        p = self.data[i]["paragraphs"][0]
        qs = p["qas"][:5]
        if len(qs) < 5 or len(self.section(i)[0]) > min(1600, self.cfg.length - 128):
            return False
        for q in qs:
            a = q["orig_answer"]
            l = a["answer_start"]
            r = l + len(a["text"])
            if a["text"] == "CANNOTANSWER" or not a["text"] or p["context"][l:r] != a["text"]:
                return False
        return True

    def episodes(self):
        ids = list(range(len(self.data)))
        random.Random(self.cfg.seed).shuffle(ids)
        seen = set()
        for i in ids:
            if self.data[i]["title"] not in seen and self.eligible(i):
                seen.add(self.data[i]["title"])
                yield self.build(i)

    def build(self, i):
        cfg = self.cfg
        n = cfg.length
        rng = random.Random(100003 * cfg.seed + i)
        ids, offsets, start = self.section(i)
        pool = [j for j in range(len(self.data)) if self.data[i]["title"] != self.data[j]["title"]]
        rng.shuffle(pool)
        before = []
        after = []
        boundary = rng.randrange(64, n - len(ids) - 63)
        while len(before) < boundary:
            before.extend(self.section(pool.pop())[0])
        while len(after) < n - boundary - len(ids):
            after.extend(self.section(pool.pop())[0])
        seq = before[-boundary:] + ids + after[: n - boundary - len(ids)]
        pages = tuple(
            self.tok.decode(seq[j : j + cfg.page_size]) for j in range(0, n, cfg.page_size)
        )
        doc = Document(str(i), tuple(seq), pages)
        turns = []
        labels = {}
        for t, q in enumerate(self.data[i]["paragraphs"][0]["qas"][:5], 1):
            a = q["orig_answer"]
            l = a["answer_start"] + start
            r = l + len(a["text"])
            coords = [j + boundary for j, (u, v) in enumerate(offsets) if u < r and v > l]
            if not coords or a["text"] not in self.tok.decode(seq[coords[0] : coords[-1] + 1]):
                raise ValueError("Evidence token alignment failed")
            refs = (a["text"],) + tuple(
                x["text"] for x in q["answers"] if x["text"] != "CANNOTANSWER"
            )
            labels[t] = Labels(refs, ((coords[0], coords[-1] + 1),))
            turns.append(Turn(t, q["question"], self.title(i)))
        return Episode(doc, tuple(turns), labels)


def switch_pair(a, b, *, explicit=True):
    """A constructed conversation over two disjoint, page-aligned token ranges."""
    x, y = a.document, b.document
    doc = Document(x.doc_id + "+" + y.doc_id, x.token_ids + y.token_ids,
                   x.page_texts + y.page_texts)
    turns, labels = [], {}
    for t, (ep, i) in enumerate(((a, 1), (a, 2), (b, 1), (b, 2), (a, 3)), 1):
        source = ep.turns[i - 1]
        question = source.question
        if explicit and t in (1, 3, 5):
            question = f"Regarding {source.title}, {question}"
        turns.append(Turn(t, question))
        offset = len(x.token_ids) if ep is b else 0
        spans = ep.labels[i].gold_spans
        labels[t] = replace(ep.labels[i], gold_spans=tuple((u+offset, v+offset) for u, v in spans))
    return Episode(doc, tuple(turns), labels)


class QuACSwitch(QuAC):
    """Diagnostic only. Pair consecutive eligible documents after 64 development docs."""

    def __init__(self, cfg):
        if cfg.length != 8192 or cfg.page_size != 64:
            raise ValueError("Switch diagnostic requires two aligned 4096-token halves")
        half = copy(cfg)
        half.length //= 2
        super().__init__(half)

    def episodes(self):
        pool = islice(super().episodes(), 64, None)
        for a, b in zip(pool, pool):
            yield switch_pair(a, b, explicit=self.cfg.dataset == "quac_switch")
