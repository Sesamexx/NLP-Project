"""Stream project JSONL tasks into the shared runner, with labels kept off Turn."""

import json
from pathlib import Path

from ..contracts import Document, Episode, Labels, Turn


def text(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("Expected nonempty text")
    return value


def references(value):
    items = value if isinstance(value, list) else [value]
    if not items or any(type(x) not in (str, int, float) for x in items):
        raise ValueError("Expected one or more answer strings or numbers")
    return tuple(text(str(x)).strip() for x in items)


class JsonLines:
    uses_qwen_tokens = True

    def __init__(self, cfg):
        from tokenizers import Tokenizer

        self.cfg = cfg
        self.path = Path(cfg.input)
        self.tok = Tokenizer.from_file(str(Path(cfg.model) / "tokenizer.json"))
        self.truncated = 0

    def episodes(self):
        with self.path.open(encoding="utf-8") as source:
            for line_no, line in enumerate(source, 1):
                if not line.strip():
                    continue
                try:
                    row = json.loads(line)
                    if not isinstance(row, dict):
                        raise ValueError("Expected a JSON object")
                    context, pairs = self.unpack(row)
                    yield self.build(line_no, text(context), pairs)
                except (ValueError, KeyError, TypeError) as exc:
                    raise ValueError(f"{self.path.name}:{line_no}: {exc}") from exc

    def build(self, line_no, context, pairs):
        turns, labels = [], {}
        for i, (question, answers) in enumerate(pairs, 1):
            turns.append(Turn(i, text(question)))
            labels[i] = Labels(references(answers))
        if not turns:
            raise ValueError("Empty conversation")
        ids = self.tok.encode(context, add_special_tokens=False).ids
        limit, width = self.cfg.length, self.cfg.page_size
        if not ids:
            raise ValueError("Empty token sequence")
        if len(ids) > limit:
            left = limit // 2
            ids = ids[:left] + ids[-(limit - left):]
            self.truncated += 1
        pages = tuple(self.tok.decode(ids[j : j + width]) for j in range(0, len(ids), width))
        doc = Document(f"{self.cfg.dataset}:{self.task}:{line_no}", tuple(ids), pages)
        return Episode(doc, tuple(turns), labels)


class LongBench(JsonLines):
    metric = "qa_f1"

    @property
    def task(self):
        return self.path.stem

    def unpack(self, row):
        return row["context"], [(row["input"], row["answers"])]


class SCBench(JsonLines):
    metrics = {
        "scbench_qa_eng": "qa_f1",
        "scbench_kv": "value_hit",
        "scbench_mf": "number_hit",
        "scbench_vt": "answer_recall",
    }

    def __init__(self, cfg):
        super().__init__(cfg)
        self.task = self.path.stem
        if self.task not in self.metrics:
            raise ValueError(f"Unsupported SCBench task: {self.task}")
        self.metric = self.metrics[self.task]

    def unpack(self, row):
        context = row.get("context")
        if context is None:
            context = row["input"]
        if isinstance(context, list):
            context = ", ".join(map(str, context))
        pairs = [(t["input"], t["answer"]) for t in row["multi_turns"][:5]]
        return context, pairs


class Ruler(JsonLines):
    metric = "answer_recall"

    @property
    def task(self):
        return f"{self.path.parent.name}-{self.path.stem}"

    def unpack(self, row):
        context = text(row["context"])
        question = row.get("question")
        if not question:
            # In the project files, input is instructions + context + query.
            # Only the query belongs in TurnView. Never forward the full document.
            _, found, question = text(row["input"]).partition(context)
            if not found or not question.strip() or context in question:
                raise ValueError("Cannot separate RULER query from context")
        return context, [(text(question).strip(), row["outputs"])]
