"""Register dataset adapters here. Import tokenizers only when used."""

from .benchmarks import LongBench, Ruler, SCBench
from .quac import QuAC, QuACSwitch
from .tiny import Tiny
from .prepared import Prepared


DATASETS = {
    "tiny": Tiny,
    "quac": QuAC,
    "quac_switch": QuACSwitch,
    "quac_switch_implicit": QuACSwitch,
    "longbench": LongBench,
    "scbench": SCBench,
    "ruler": Ruler,
}


DATASETS.update(dict.fromkeys(("coqa", "doqa", "multi"), Prepared))
