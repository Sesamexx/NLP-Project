"""Whitespace-token fixtures use synthetic IDs, not a language model vocabulary."""

import json
from pathlib import Path

from ..contracts import Document, Episode, Labels, Turn


class Tiny:
    def __init__(self, cfg):
        self.cfg = cfg

    def episodes(self):
        width = self.cfg.page_size
        for line in Path(self.cfg.input).read_text(encoding="utf8").splitlines():
            r = json.loads(line)
            words = r["text"].split()
            texts = tuple(" ".join(words[j : j + width]) for j in range(0, len(words), width))
            doc = Document(r["doc_id"], tuple(range(len(words))), texts)
            turns = []
            labels = {}
            for t, x in enumerate(r["turns"], 1):
                turns.append(Turn(t, x["question"], r.get("title")))
                span = x.get("span")
                labels[t] = Labels(tuple(x.get("references", [])), (tuple(span),) if span else None)
            yield Episode(doc, tuple(turns), labels)
