"""Register label-free policies here. Keep optional imports out of module scope."""

from ..contracts import PageLayout
from .basic import METHODS, BasicSelector
from .window import WindowSelector
from .online import NAMES, Online
from .retention import FRACTIONS, Retention


SELECTORS = {
    **dict.fromkeys(METHODS, BasicSelector),
    "sliding_window": WindowSelector,
    "sink_window": WindowSelector,
}


def layout_for(name, length, page_size):
    # Replay must derive the same constraints without instantiating a selector.
    return PageLayout(length, page_size, pin_first=name != "sliding_window")


SELECTORS.update(dict.fromkeys(NAMES, Online))


SELECTORS.update(dict.fromkeys(FRACTIONS, Retention))
