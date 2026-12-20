"""Register backends here. Import accelerator libraries only when used."""

from .reference import ReferenceBackend

BACKENDS = {"reference": ReferenceBackend}
