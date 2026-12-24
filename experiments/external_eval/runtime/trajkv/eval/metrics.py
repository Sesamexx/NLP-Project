"""Use null for unavailable metrics, including turnover on the first turn."""

import re
import string
from collections import Counter

from ..pages import evidence


def normalize(s):
    return re.sub(
        r"\b(a|the|an)\b", " ", s.lower().translate(str.maketrans("", "", string.punctuation))
    ).split()


def f1(answer, ref):
    x, y = normalize(answer), normalize(ref)
    return 2 * sum((Counter(x) & Counter(y)).values()) / max(len(x) + len(y), 1)


def evaluate(layout, pages, previous, labels, answer=None):
    g = evidence(layout, labels.gold_spans)
    return {
        "hit": int(g.issubset(pages)) if g else None,
        "recall": len(g.intersection(pages)) / len(g) if g else None,
        "new_pages": len(set(pages) - set(previous)) if previous else None,
        "f1": max((f1(answer, r) for r in labels.references), default=None)
        if answer is not None
        else None,
    }
