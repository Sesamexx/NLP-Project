"""Register dataset adapters here. Import tokenizers only when used."""

from .benchmarks import LongBench, Ruler, SCBench
from .quac import QuAC
from .tiny import Tiny

DATASETS = {
    "tiny": Tiny,
    "quac": QuAC,
    "longbench": LongBench,
    "scbench": SCBench,
    "ruler": Ruler,
}
