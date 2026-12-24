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


def local(scores, before=2, after=8, decay=0.8):
    y = list(scores)
    for j, v in enumerate(scores):
        if not v:
            continue
        for i in range(max(0, j - before), min(len(scores), j + after + 1)):
            y[i] = max(y[i], v * decay ** abs(i - j))
    return y


ROUTES = ("route_local", "route_reuse", "route_both")
ADAPTIVE = ("adaptive_local_ema", "adaptive_reuse", "adaptive_peak")
SMOOTHED = ("ema", "local_ema", "reuse_ema", "reuse_local_ema", *ROUTES, *ADAPTIVE)
EXPANDED = ("local", "local_ema", "frozen_local", "reuse_local_ema",
            "route_local", "route_both", *ADAPTIVE)
REUSE = ("reuse_ema", "reuse_local_ema", "route_reuse", "route_both", "adaptive_reuse")
METHODS = ("current", "full", "frozen", "local", "frozen_local", *SMOOTHED)


class BasicSelector:
    def __init__(self, name, alpha=0.6, before=2, after=8, decay=0.8):
        if name not in METHODS or not 0 <= alpha <= 1 or not 0 <= decay <= 1:
            raise ValueError("Invalid selector, history weight or decay")
        if type(before) is not int or type(after) is not int or min(before, after) < 0:
            raise ValueError("Expected nonnegative integer page radii")
        self.name, self.alpha = name, alpha
        self.before, self.after, self.decay = before, after, decay

    def reset(self, doc, layout):
        if len(doc.page_texts) != layout.n_pages:
            raise ValueError("Page text count mismatch")
        self.layout = layout
        self.pages = [Counter(words(x)) for x in doc.page_texts]
        self.df = Counter(w for p in self.pages for w in p)
        self.previous = None
        self.first = None

    @staticmethod
    def query_words(view):
        return sorted(set(words((view.turn.title or "") + " " + view.turn.question)))

    def relevance(self, view):
        q = self.query_words(view)
        raw = [
            sum(
                math.log((len(self.pages) + 1) / (self.df[w] + 0.5)) * p[w] * 2.2 / (p[w] + 1.2)
                for w in q
                if w in p
            )
            for p in self.pages
        ]
        denom = max(raw) or 1
        return [x / denom for x in raw]

    def select(self, view, budget):
        if self.name == "full":
            return Selection(tuple(range(self.layout.n_pages)))
        if self.name in ("frozen", "frozen_local") and self.first is not None:
            return self.first
        return self.choose(view, budget, self.relevance(view))

    def choose(self, view, budget, s):
        """The sweep reuses question scores across settings, never across questions."""
        current = s
        if self.name in SMOOTHED and self.previous is not None:
            alpha = self.alpha
            if self.name in ADAPTIVE:
                # React only when the new peak has at least two distinct lexical cues.
                peak = max(range(len(s)), key=s.__getitem__)
                shifted = peak not in view.hot_pages
                if self.name == "adaptive_peak":
                    # A previous topic can remain cached long after it stopped being dominant.
                    old = max(range(len(s)), key=self.previous.__getitem__)
                    shifted = not old - self.before <= peak <= old + self.after
                if shifted and len(self.pages[peak].keys() & set(self.query_words(view))) >= 2:
                    alpha = min(alpha, 0.25)
            s = [(1 - alpha) * x + alpha * y for x, y in zip(s, self.previous)]
        self.previous = s
        if self.name in EXPANDED:
            s = local(s, self.before, self.after, self.decay)
        if self.name in REUSE:
            # Score a saved page transfer as 5% of a normalized single-query peak.
            hot = set(view.hot_pages)
            s = [v + (0.05 if i in hot else 0) for i, v in enumerate(s)]
        if self.name in ROUTES:
            # Restrict the action to one complete EMA, Frozen or Current selection.
            # Keep the raw EMA state even when another candidate wins.
            ema = top(self.layout, self.previous, budget)
            frozen = self.first.page_ids if self.first is not None else ema
            choices = (ema, frozen, top(self.layout, current, budget))
            pages = max(choices, key=lambda ids: math.fsum(s[i] for i in ids))
        else:
            pages = top(self.layout, s, budget)
        result = Selection(pages, tuple(s))
        if self.first is None:
            self.first = result
        return result
