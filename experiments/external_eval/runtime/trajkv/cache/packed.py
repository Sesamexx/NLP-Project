"""One host stack and one CUDA transfer per cold page, including the prefix."""

from .two_tier import TwoTierBackend


class PackedBackend(TwoTierBackend):
    def _copy_range(self, start, stop):
        if self.device is None or self.device.type != "cuda":
            return super()._copy_range(start, stop)
        import torch

        tensors = [
            t[:, :, start:stop, :]
            for layer in self.source.source.layers
            for t in (layer.keys, layer.values)
        ]
        block = torch.stack(tensors, dim=0).to(self.device)
        parts = block.unbind(0)
        return tuple(zip(parts[::2], parts[1::2])), block.numel() * block.element_size()
