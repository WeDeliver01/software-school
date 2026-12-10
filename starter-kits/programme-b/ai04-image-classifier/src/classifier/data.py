"""Datasets, transforms and loaders.

Folder layout: data/images/{train,val,test}/<category>/*.jpg
"""

from __future__ import annotations

from pathlib import Path

import torch
from torch.utils.data import DataLoader
from torchvision import datasets, transforms  # noqa: F401  (you will need transforms)

from .config import Config
from .labels import CATEGORIES
from .preprocess import to_array


class EvalTransform:
    """Deterministic transform: exactly the preprocessing the service uses.

    Validation, test, export checks and the API must all see the same numbers
    for the same photo, so this calls preprocess.to_array rather than
    rebuilding the steps with torchvision.
    """

    def __init__(self, image_size: int, mean, std):
        self.image_size, self.mean, self.std = image_size, mean, std

    def __call__(self, img):
        return torch.from_numpy(to_array(img, self.image_size, self.mean, self.std)[0])


def build_transforms(cfg: Config, train: bool):
    """Return the transform for one split.

    train=False: return EvalTransform(cfg.image_size, cfg.mean, cfg.std).
    train=True: augmentation driven by cfg.augment, then ToTensor and
    Normalize(cfg.mean, cfg.std). The output must be a float tensor of shape
    (3, cfg.image_size, cfg.image_size). Only use augmentations that make
    sense for product photos, and justify them in your training plan.
    """
    raise NotImplementedError("TODO: training and evaluation transforms")


def make_loaders(cfg: Config) -> tuple[DataLoader, DataLoader]:
    """Return (train_loader, val_loader).

    - Build ImageFolder datasets for data_dir/train and data_dir/val. Check
      that dataset.classes == CATEGORIES and raise ValueError if not.
    - Training: augmented transform, shuffled with a generator seeded from
      cfg.seed; if cfg.subset is set, use only that many training images.
    - Validation: the deterministic transform, not shuffled.
    - Never read the test split here.
    """
    raise NotImplementedError("TODO: datasets and loaders")


def _check_classes(folder: Path, classes: list[str]) -> None:
    if classes != CATEGORIES:
        raise ValueError(f"{folder} has classes {classes}, expected {CATEGORIES}")
