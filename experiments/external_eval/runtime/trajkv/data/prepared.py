"""Prebuilt multilingual-source English QA sessions, exact token sequences."""

import json
from pathlib import Path

from ..contracts import Document, Episode, Labels, Turn


class Prepared:
    uses_qwen_tokens = True

    def __init__(self, cfg):
        from tokenizers import Tokenizer

        self.cfg = cfg
        self.tok = Tokenizer.from_file(str(Path(cfg.model) / "tokenizer.json"))

    def episodes(self):
        w = self.cfg.page_size
        with open(self.cfg.input) as f:
            for line in f:
                r = json.loads(line)
                ids = tuple(r["ids"])
                if len(ids) != self.cfg.length or w != 64:
                    raise ValueError("Use the prepared context length and 64-token pages")
                pages = tuple(self.tok.decode(ids[i : i + w]) for i in range(0, len(ids), w))
                turns = []
                labels = {}
                for i, t in enumerate(r["turns"], 1):
                    turns.append(Turn(i, t["q"]))
                    labels[i] = Labels(tuple(t["refs"]), tuple(map(tuple, t["spans"])) or None)
                yield Episode(Document(r["doc"], ids, pages), tuple(turns), labels)
