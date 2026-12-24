"""Zero-based document pages. Prefix and generated tokens are not pages."""

from math import floor

from .contracts import PageLayout


def page_budget(layout, fraction):
    if not 0 < fraction <= 1:
        raise ValueError("Budget fraction must be in (0, 1]")
    k = floor(fraction * layout.n_pages)
    if k < len(layout.fixed):
        raise ValueError("Budget cannot cover required pages")
    return k


def validate(layout: PageLayout, pages, k):
    if any(type(i) is not int or not 0 <= i < layout.n_pages for i in pages):
        raise ValueError("Invalid page ID")
    if (
        tuple(sorted(set(pages))) != tuple(pages)
        or len(pages) != k
        or not layout.fixed.issubset(pages)
    ):
        raise ValueError("Page IDs must be sorted, unique, within budget and include fixed pages")


def indices(layout, pages, prefix):
    validate(layout, pages, len(pages))
    result = list(range(prefix))
    for i in pages:
        result.extend(
            range(
                prefix + i * layout.page_size,
                prefix + min(layout.length, (i + 1) * layout.page_size),
            )
        )
    return result


def evidence(layout, spans):
    if spans is None:
        return None
    result = set()
    for start, end in spans:
        if not 0 <= start < end <= layout.length:
            raise ValueError("Invalid half-open evidence span")
        result.update(range(start // layout.page_size, (end - 1) // layout.page_size + 1))
    return result or None


def top(layout, scores, k, must=(), exclude=()):
    if len(scores) != layout.n_pages:
        raise ValueError("One score per page required")
    req = set(must) | layout.fixed
    banned = set(exclude)
    if req & banned or len(req) > k or k > layout.n_pages - len(banned):
        raise ValueError("Infeasible page constraints")
    rank = sorted(set(range(layout.n_pages)) - req - banned, key=lambda i: (-scores[i], i))
    result = tuple(sorted(req | set(rank[: k - len(req)])))
    validate(layout, result, k)
    return result
