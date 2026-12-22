"""The reference keeps a full source. It makes no device memory saving claim."""

from ..contracts import CacheView, PrefillResult
from ..pages import indices


def fake_prefill(doc, prefix=3):
    # Two layers of keys and values with distinct tags and position IDs.
    n = prefix + len(doc.token_ids)
    source = tuple(tuple((tag, i) for i in range(n)) for tag in ("k0", "v0", "k1", "v1"))
    return PrefillResult(source, prefix, len(doc.token_ids))


class ReferenceBackend:
    def load(self, source, layout):
        if source.length != layout.length:
            raise ValueError("Source length mismatch")
        self.source, self.layout = source, layout

    def materialize(self, page_ids):
        src = self.source
        ix = indices(self.layout, page_ids, src.prefix_length)
        h2d = None
        if isinstance(src.source, tuple):
            kv = tuple([layer[i] for i in ix] for layer in src.source)
        else:
            import torch
            from transformers import DynamicCache

            ids = torch.tensor(ix, device=src.source.layers[0].keys.device, dtype=torch.long)
            kv = DynamicCache(
                (layer.keys.index_select(2, ids), layer.values.index_select(2, ids))
                for layer in src.source.layers
            )
            if ids.device.type == "cuda":
                h2d = 0  # No KV tensor payload is fetched from the host.
        return CacheView(kv, src.prefix_length + src.length, len(ix), h2d)

    def close(self):
        self.source = None


def check_view(view, src, layout, pages):
    # Independent slice walk. Works with a partial last page and arbitrary prefix.
    expected = list(range(src.prefix_length))
    keep = set(pages)
    expected.extend(
        src.prefix_length + i for i in range(src.length) if i // layout.page_size in keep
    )
    if (view.physical_length, view.next_position) != (
        len(expected),
        src.prefix_length + src.length,
    ):
        raise ValueError("Cache length or next position mismatch")
    if isinstance(src.source, tuple):
        if view.past_key_values != tuple([layer[i] for i in expected] for layer in src.source):
            raise ValueError("Simulated KV mismatch")
    else:
        import torch

        for layer, other in zip(src.source.layers, view.past_key_values.layers, strict=True):
            for a, b in ((layer.keys, other.keys), (layer.values, other.values)):
                if not torch.equal(a[:, :, expected, :].to(b.device), b):
                    raise ValueError("KV mismatch")
