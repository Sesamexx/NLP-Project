"""Register backends here. Import accelerator libraries only when used."""

from .reference import ReferenceBackend
from .two_tier import TwoTierBackend

BACKENDS = {"reference": ReferenceBackend, "two_tier": TwoTierBackend}
