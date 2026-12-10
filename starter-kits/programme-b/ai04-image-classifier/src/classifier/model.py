"""Model definitions and checkpoint loading."""

from __future__ import annotations

from pathlib import Path

import torch
from torch import nn
from torchvision import models  # noqa: F401  (pretrained architectures)

from .labels import NUM_CLASSES


def build_model(arch: str, num_classes: int = NUM_CLASSES, pretrained: bool = False,
                freeze_backbone: bool = False) -> nn.Module:
    """Return a model that maps (N, 3, H, W) images to (N, num_classes) logits.

    Support at least:
      - "small_cnn": a small convolutional network trained from scratch
        (conv, batch norm, ReLU and pooling blocks, global average pooling,
        dropout, linear head). Used by the smoke and synthetic configs.
      - "mobilenet_v3_small" and "resnet18" from torchvision: pretrained
        ImageNet weights when pretrained=True, with the final layer replaced
        by a new num_classes head.
    With freeze_backbone=True only the new head's parameters require grad.
    Raise ValueError for an unknown arch.
    """
    raise NotImplementedError("TODO: build_model")


def load_checkpoint(run_dir: str | Path) -> tuple[nn.Module, dict]:
    """Load model.pt from a run folder. Returns (model in eval mode, metadata)."""
    ckpt = torch.load(Path(run_dir) / "model.pt", map_location="cpu", weights_only=False)
    meta = ckpt["meta"]
    model = build_model(meta["arch"], len(meta["categories"]), pretrained=False)
    model.load_state_dict(ckpt["state_dict"])
    model.eval()
    return model, meta
