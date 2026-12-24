"""Register backends here. Import accelerator libraries only when used."""

from .reference import ReferenceBackend
from .two_tier import TwoTierBackend
from .packed import PackedBackend
from .token_major import TokenMajorBackend


BACKENDS = {"reference": ReferenceBackend, "two_tier": TwoTierBackend}


BACKENDS["packed"] = PackedBackend


BACKENDS["token_major"] = TokenMajorBackend
