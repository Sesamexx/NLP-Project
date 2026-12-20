"""Label-free baselines with lexical page scoring and optional history or neighbors."""

import math
import re
from collections import Counter

from ..contracts import Selection
from ..pages import top

STOP = {
    "a",
    "an",
    "the",
    "of",
    "and",
    "on",
    "for",
    "to",
    "at",
    "in",
    "was",
    "what",
    "do",
    "did",
    "he",
    "her",
    "it",
    "or",
    "with",
    "there",
    "you",
    "have",
    "is",
    "could",
    "as",
    "that",
    "does",
    "him",
    "this",
    "into",
    "before",
    "about",
    "other",
    "who",
    "how",
    "she",
    "they",
    "are",
    "were",
    "his",
    "had",
    "any",
    "where",
    "which",
    "can",
    "their",
    "after",
    "when",
    "so",
    "these",
    "some",
    "has",
    "from",
    "by",
    "be",
    "during",
    "more",
    "why",
}


def words(text):
    return [x for x in re.findall(r"[a-z0-9]+", text.lower()) if x not in STOP]


def local(scores):
    y = list(scores)
    for j, v in enumerate(scores):
        for i in range(max(0, j - 2), min(len(scores), j + 9)):
            y[i] = max(y[i], v * 0.8 ** abs(i - j))
    return y


METHODS = ("current", "full", "frozen", "ema", "local", "local_ema")


class BasicSelector:
    def __init__(self, name, alpha=0.6):
        if name not in METHODS or not 0 <= alpha <= 1:
            raise ValueError("Invalid selector or alpha")
        self.name, self.alpha = name, alpha

    def reset(self, doc, layout):
        if len(doc.page_texts) != layout.n_pages:
            raise ValueError("Page text count mismatch")
        self.layout = layout
        self.pages = [Counter(words(x)) for x in doc.page_texts]
        self.df = Counter(w for p in self.pages for w in p)
        self.previous = None
        self.first = None

    def select(self, view, budget):
        if self.name == "full":
            return Selection(tuple(range(self.layout.n_pages)))
        if self.name == "frozen" and self.first is not None:
            return self.first
        q = sorted(set(words((view.turn.title or "") + " " + view.turn.question)))
        raw = [
            sum(
                math.log((len(self.pages) + 1) / (self.df[w] + 0.5)) * p[w] * 2.2 / (p[w] + 1.2)
                for w in q
                if w in p
            )
            for p in self.pages
        ]
        denom = max(raw) or 1
        s = [x / denom for x in raw]
        if self.name in ("ema", "local_ema") and self.previous is not None:
            s = [(1 - self.alpha) * x + self.alpha * y for x, y in zip(s, self.previous)]
        self.previous = s
        if self.name in ("local", "local_ema"):
            s = local(s)
        result = Selection(top(self.layout, s, budget), tuple(s))
        if self.first is None:
            self.first = result
        return result
