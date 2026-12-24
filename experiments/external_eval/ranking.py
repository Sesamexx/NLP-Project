"""Online cold-page ranking at an exact Reuse turnover budget."""

from math import log, sqrt, fsum
from trajkv.contracts import Selection, TurnView
from trajkv.pages import validate
from trajkv.selection.basic import BasicSelector, local

METHODS = ("reuse", "diversity", "coverage", "query")


class Ranker:
    def __init__(self, rule, branch=False):
        assert rule in METHODS
        self.rule = rule
        self.branch = branch

    def reset(self, doc, layout):
        self.layout = layout
        self.shadow = BasicSelector("reuse_local_ema")
        self.shadow.reset(doc, layout)
        self.base = ()
        self.idf = {w: log((layout.n_pages + 1) / (f + 0.5)) for w, f in self.shadow.df.items()}
        if self.rule == "diversity":
            self.v = []
            for p in self.shadow.pages:
                v = {w: (1 + log(n)) * self.idf[w] for w, n in p.items()}
                norm = sqrt(fsum(x * x for x in v.values())) or 1
                self.v.append({w: x / norm for w, x in v.items()})
            self.sims = {}

    def cosine(self, i, j):
        k = min(i, j), max(i, j)
        if k not in self.sims:
            a, b = self.v[i], self.v[j]
            self.sims[k] = fsum(x * b.get(w, 0) for w, x in a.items())
        return self.sims[k]

    def select(self, view, budget):
        anchor = self.base
        shadow_view = TurnView(view.turn, (), anchor)
        raw = self.shadow.relevance(shadow_view)
        self.base = self.shadow.choose(shadow_view, budget, raw).page_ids
        old = anchor if self.branch else view.hot_pages
        self.start = old
        self.quota = len(set(self.base) - set(anchor))
        scores = local(self.shadow.previous)
        if not old or self.rule == "reuse":
            assert old == anchor
            return Selection(self.base, tuple(scores))
        validate(self.layout, old, budget)
        fixed = self.layout.fixed
        n = self.quota
        # Freeze the eviction rule. Pages dropped this turn cannot be reloaded.
        keep = set(fixed) | set(
            sorted(set(old) - fixed, key=lambda p: (-scores[p], p))[: budget - len(fixed) - n]
        )
        cold = set(range(self.layout.n_pages)) - set(old)
        if self.rule == "query":
            current = local(raw)
            pick = sorted(cold, key=lambda p: (-0.5 * (scores[p] + current[p]), -scores[p], p))[:n]
            keep.update(pick)
        elif self.rule == "coverage":
            terms = set(self.shadow.query_words(shadow_view)) & self.idf.keys()
            scale = fsum(self.idf[w] for w in sorted(terms)) or 1
            for i in keep:
                terms.difference_update(self.shadow.pages[i].keys())
            for _ in range(n):
                bonus = {
                    i: fsum(self.idf[w] for w in sorted(terms) if w in self.shadow.pages[i]) / scale
                    for i in cold
                }
                best = max(cold, key=lambda i: (scores[i] + 0.35 * bonus[i], scores[i], -i))
                keep.add(best)
                cold.remove(best)
                terms.difference_update(self.shadow.pages[best].keys())
        else:
            sim = {i: 0 for i in cold}
            check = keep
            for _ in range(n):
                for i in cold:
                    sim[i] = max(sim[i], max(self.cosine(i, j) for j in check))
                best = max(cold, key=lambda i: (scores[i] * (1 - 0.35 * sim[i]), scores[i], -i))
                keep.add(best)
                cold.remove(best)
                check = (best,)
        ids = tuple(sorted(keep))
        validate(self.layout, ids, budget)
        assert len(keep - set(old)) == n
        return Selection(ids, tuple(scores))
