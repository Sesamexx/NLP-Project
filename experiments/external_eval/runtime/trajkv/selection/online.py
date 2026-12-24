"""Online policies. The only external state is the previous working set."""

from math import sqrt

from ..contracts import Selection
from ..pages import top
from .basic import BasicSelector, local

NAMES = (
    "fast_first",
    "fixed59",
    "novelty",
    "forward",
    "wide_reuse",
    "cover",
    "cover_alpha",
    "cover_bonus",
    "similarity",
    "cover_wide",
    "cover_both",
    "stable",
    "cold",
    "discount",
)


def ema(prev, s, a):
    if prev is None:
        return list(s)
    return [a * y + round(1 - a, 12) * x for x, y in zip(s, prev)]


def coverage(s, hot):
    total = sum(x * x for x in s)
    return sum(s[i] ** 2 for i in hot) / total if total else 1.0


def cosine(a, b):
    den = sqrt(sum(x * x for x in a) * sum(x * x for x in b))
    return sum(x * y for x, y in zip(a, b)) / den if den else 1.0


class Online(BasicSelector):
    def __init__(self, name):
        if name not in NAMES:
            raise ValueError(name)
        super().__init__("local_ema")
        self.method = name

    def reset(self, doc, layout):
        super().reset(doc, layout)
        self.fast = self.slow = None
        self.pressure = 0.0

    def select(self, view, budget):
        return self.pick(self.relevance(view), set(view.hot_pages), budget)

    def pick(self, s, hot, budget):
        name = self.method
        old = self.slow
        self.slow = ema(old, s, 0.9)
        if name in ("fast_first", "forward", "fixed59", "novelty", "wide_reuse"):
            self.fast = ema(self.fast, s, 0.6)

            def expand(a):
                before = int(name in ("fast_first", "wide_reuse"))
                return [x + 0.05 * (i in hot) for i, x in enumerate(local(a, before, 12))]

            combined = [max(x, 0.55 * y) for x, y in zip(self.fast, self.slow)]
            score = expand(self.fast if name == "wide_reuse" else combined)
            must = set()
            if name in ("fixed59", "novelty"):
                signal = 0.0
                if old and max(old) > 0 and max(s) > 0:
                    peak = max(range(len(s)), key=s.__getitem__)
                    signal = 1 - local(old, 0, 12)[peak] / max(old)
                self.pressure = max(signal, 0.65 * self.pressure)
                slots = budget - len(self.layout.fixed)
                fraction = (9 - 7 * self.pressure) / 14 if name == "novelty" else 9 / 14
                q = round(slots * fraction)
                for a, n in ((self.fast, slots - q), (self.slow, q)):
                    vals = expand(a)
                    free = set(range(len(s))) - self.layout.fixed
                    must.update(sorted(free, key=lambda i: (-vals[i], i))[:n])
            return Selection(top(self.layout, score, budget, must=must), tuple(score))

        # Smooth gating. Use no topic labels, thresholds, or question index.
        c = coverage(s, hot)
        if name == "similarity" and self.fast:
            c = cosine(local(self.fast), local(s))
        a = 0.4 + 0.45 * c
        bonus = 0.1 * c
        if name == "cover_bonus":
            a = 0.6
        if name in ("cover_alpha", "stable", "cold", "discount"):
            bonus = 0.05
        if name == "stable":
            a = 0.7
        if name == "cold":
            a = 0.45
        if name == "discount":
            a = 0.6
            bonus = 0.025
        self.fast = ema(self.fast, s, a)
        before, after = (1, 12) if name == "cover_wide" else (2, 8)
        v = self.fast
        if name == "cover_both":
            v = [max(x, 0.55 * y) for x, y in zip(v, self.slow)]
        score = [x + bonus * (i in hot) for i, x in enumerate(local(v, before, after))]
        return Selection(top(self.layout, score, budget), tuple(score))
