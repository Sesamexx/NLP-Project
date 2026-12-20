"""Label-dependent diagnostics. Always start from Current."""

import random

from ..contracts import Selection
from ..pages import top

DIAGNOSTICS = ("oracle", "sham", "drop_gold")


def intervene(name, layout, current, gold, seed):
    if name not in DIAGNOSTICS or not gold or current.page_scores is None:
        raise ValueError("Diagnostics require a scored selection and nonempty gold")
    k = len(current.page_ids)
    scores = current.page_scores
    if name == "drop_gold":
        pages = top(layout, scores, k, exclude=gold)
    else:
        pages = top(layout, scores, k, must=gold)
        if name == "sham":
            base = set(current.page_ids)
            pool = sorted(set(range(layout.n_pages)) - base - gold)
            replace = len(gold - base)
            if len(pool) < replace:
                raise ValueError("Insufficient cold pages for sham")
            fake = random.Random(seed).sample(pool, replace)
            pages = tuple(sorted((set(pages) & base) | set(fake)))
    return Selection(pages, scores)
