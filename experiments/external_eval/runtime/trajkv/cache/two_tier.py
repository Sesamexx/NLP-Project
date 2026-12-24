"""Lossless page cache with an authoritative host copy and reusable hot pages."""

from ..contracts import CacheView
from ..pages import validate


class TwoTierBackend:
    def __init__(self):
        self.source = None
        self.layout = None
        self.device = None
        self.hot = {}
        self.prefix = None

    def load(self, source, layout):
        self.close()
        if source.length != layout.length:
            raise ValueError("Source length mismatch")
        if not isinstance(source.source, tuple):
            from transformers import DynamicCache

            self.device = source.source.layers[0].keys.device
            if self.device.type != "cpu":
                # Replace the shared PrefillResult payload too, so the runner
                # cannot keep the original full GPU cache alive for verification.
                source.source = DynamicCache(
                    (layer.keys.to("cpu"), layer.values.to("cpu"))
                    for layer in source.source.layers
                )
        self.source, self.layout = source, layout

    def _copy_range(self, start, stop):
        src = self.source.source
        if isinstance(src, tuple):
            return tuple(layer[start:stop] for layer in src), 0

        layers = []
        transferred = 0
        for layer in src.layers:
            pair = []
            for tensor in (layer.keys, layer.values):
                part = tensor[:, :, start:stop, :]
                hot = part.contiguous().to(self.device, copy=True)
                if self.device.type == "cuda":
                    transferred += hot.numel() * hot.element_size()
                pair.append(hot)
            layers.append(tuple(pair))
        return tuple(layers), transferred

    def materialize(self, page_ids):
        if self.source is None:
            raise RuntimeError("No source loaded")
        validate(self.layout, page_ids, len(page_ids))
        prefix = self.source.prefix_length
        transferred = 0
        if self.prefix is None:
            self.prefix, transferred = self._copy_range(0, prefix)

        # Evict first. The host copy is immutable, so eviction needs no writeback.
        wanted = set(page_ids)
        for page in self.hot.keys() - wanted:
            del self.hot[page]
        physical = prefix
        for page in page_ids:
            start = page * self.layout.page_size
            stop = min(start + self.layout.page_size, self.layout.length)
            physical += stop - start
            if page not in self.hot:
                self.hot[page], size = self._copy_range(prefix + start, prefix + stop)
                transferred += size

        blocks = [self.prefix, *(self.hot[page] for page in page_ids)]
        if isinstance(self.source.source, tuple):
            kv = tuple([item for block in layers for item in block] for layers in zip(*blocks))
        else:
            import torch
            from transformers import DynamicCache

            # Concatenation gives generation its own writable tensors.
            kv = DynamicCache(
                (torch.cat(keys, dim=2), torch.cat(values, dim=2))
                for keys, values in (zip(*layers) for layers in zip(*blocks))
            )
        h2d = transferred if self.device is not None and self.device.type == "cuda" else None
        return CacheView(kv, prefix + self.source.length, physical, h2d)

    def clear_hot(self):
        self.hot.clear()
        self.prefix = None

    def close(self):
        self.clear_hot()
        self.source = None
        self.layout = None
        self.device = None
