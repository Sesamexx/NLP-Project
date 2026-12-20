"""Register dataset adapters here. Import tokenizers only when used."""

from .quac import QuAC
from .tiny import Tiny

DATASETS = {"tiny": Tiny, "quac": QuAC}
