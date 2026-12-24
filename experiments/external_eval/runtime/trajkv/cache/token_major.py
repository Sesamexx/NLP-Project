"""Prepack once on the host. Rebuild the layer views without a second permanent CPU copy."""

from .two_tier import TwoTierBackend


class TokenMajorBackend(TwoTierBackend):
    """Experimental. Offload includes the layout change. Charge it in load_ms."""

    def load(self, source, layout):
        super().load(source, layout)
        if self.device is None or self.device.type != "cuda":
            return
        import torch
        from transformers import DynamicCache

        # Original K,V each [batch,heads,tokens,dim]. Contiguous token-major host backing.
        layers = source.source.layers
        a = layers[0].keys
        b, h, t, d = a.shape
        self.host = torch.empty((t, len(layers), 2, b, h, d), dtype=a.dtype, device="cpu")
        view = self.host.permute(1, 2, 3, 4, 0, 5)
        for i, layer in enumerate(layers):
            view[i, 0].copy_(layer.keys)
            view[i, 1].copy_(layer.values)
        source.source = DynamicCache((v[0], v[1]) for v in view.unbind(0))

    def _copy_range(self, start, stop):
        if self.device is None or self.device.type != "cuda":
            return super()._copy_range(start, stop)
        block = self.host[start:stop].to(self.device)
        view = block.permute(1, 2, 3, 4, 0, 5)
        return tuple((v[0], v[1]) for v in view.unbind(0)), block.numel() * block.element_size()

    def close(self):
        super().close()
        self.host = None
