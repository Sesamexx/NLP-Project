"""Project baseline metrics on a 0-1 scale. Page recall is a different quantity."""

import re

from .metrics import f1


def task_score(metric, answer, refs):
    if answer is None or not refs:
        return None
    if metric == "qa_f1":
        first = answer.strip().split("\n", 1)[0]
        return max(f1(candidate, ref) for candidate in (answer, first) for ref in refs)
    if metric == "answer_recall":
        prediction = answer.lower()
        return sum(ref.lower() in prediction for ref in refs) / len(refs)
    if metric == "value_hit":
        target = refs[0].strip('"').lower()
        return int(bool(target) and target in answer.lower())
    if metric == "number_hit":
        # A complete number avoids giving credit for e.g. 42 in 142.
        return int(refs[0] in re.findall(r"-?\d+(?:\.\d+)?", answer))
    raise ValueError(f"Unknown task metric: {metric}")
