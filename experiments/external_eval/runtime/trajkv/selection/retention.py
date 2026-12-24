"""Minimize page churn for a prescribed fraction of the best free-page score."""

from math import fsum, isfinite

from ..contracts import Selection
from ..pages import top, validate
from .basic import BasicSelector, local
from .online import coverage, ema

FRACTIONS = {
    "keep_auto": None,
    "keep98": 0.98,
    "keep95": 0.95,
    "keep90": 0.90,
    "keep95_gate": 0.95,
    "keep95_current": 0.95,
}


def minimum_load(layout, scores, previous, budget, rho):
    """Exact for nonnegative additive scores, equal page costs and fixed K.

    With j swaps the best choice retains K-j top hot pages and takes the
    best j cold pages (K here excludes mandatory pages). Walk those swaps
    in order until the relative score constraint holds. Ties favor hot pages.
    """
    if not 0 <= rho <= 1 or not all(isfinite(v) and v >= 0 for v in scores):
        raise ValueError("Expected finite nonnegative scores and rho in [0,1]")
    best = top(layout, scores, budget)
    if not previous:
        return best
    validate(layout, previous, budget)
    fixed = layout.fixed
    old = set(previous)
    free = old - fixed
    target = rho * fsum(scores[i] for i in best if i not in fixed)
    # Retain lower IDs on a tie, matching the deterministic ranking in top.
    victims = sorted(free, key=lambda i: (scores[i], -i))
    candidates = sorted(set(range(layout.n_pages)) - old, key=lambda i: (-scores[i], i))
    score = fsum(scores[i] for i in free)
    for i, j in zip(victims, candidates):
        if score >= target:
            break
        if scores[j] <= scores[i]:
            break
        free.remove(i)
        free.add(j)
        score = fsum(scores[x] for x in free)
    if score < target:
        raise ArithmeticError("Feasible target was not reached")
    chosen = tuple(sorted(free | fixed))
    validate(layout, chosen, budget)
    return chosen


class Retention(BasicSelector):
    def __init__(self, name):
        super().__init__("local_ema")
        self.rule = name

    def select(self, view, budget):
        s = self.relevance(view)
        a = 0.6
        if self.rule == "keep95_gate":
            a = 0.4 + 0.45 * coverage(s, view.hot_pages)
        if self.rule == "keep95_current":
            a = 0.0
        self.previous = ema(self.previous, s, a)
        scores = local(self.previous)
        rho = FRACTIONS[self.rule]
        if rho is None:
            # Tighten the score target when most lexical support is cold.
            rho = 0.99 - 0.09 * coverage(s, view.hot_pages)
        pages = minimum_load(self.layout, scores, view.hot_pages, budget, rho)
        return Selection(pages, tuple(scores))
