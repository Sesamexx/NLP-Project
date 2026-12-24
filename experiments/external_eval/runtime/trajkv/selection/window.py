"""Query-independent windows over document pages. The prompt is outside the budget."""

from ..contracts import Selection


class WindowSelector:
    def __init__(self, name):
        if name not in ("sliding_window", "sink_window"):
            raise ValueError("Unknown window type")
        self.sink = name == "sink_window"

    def reset(self, doc, layout):
        self.n = layout.n_pages

    def select(self, view, budget):
        if not 1 <= budget <= self.n or (self.sink and budget < min(2, self.n)):
            raise ValueError("Infeasible window size")
        # Keep page zero inside the budget only for the sink control.
        head = (0,) if self.sink else ()
        tail = range(self.n - budget + len(head), self.n)
        return Selection(head + tuple(tail))
