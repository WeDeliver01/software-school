"""Training configuration, loaded from a YAML file in configs/.

Keep every setting that changes a run in the YAML file, not in code, so that
each run in your experiment log can be repeated from its config alone.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, field, fields
from pathlib import Path

import yaml

IMAGENET_MEAN = (0.485, 0.456, 0.406)
IMAGENET_STD = (0.229, 0.224, 0.225)


@dataclass
class Config:
    run_name: str = "baseline"
    data_dir: str = "data/images"
    output_dir: str = "models"
    arch: str = "mobilenet_v3_small"   # small_cnn | mobilenet_v3_small | resnet18
    pretrained: bool = True
    freeze_backbone: bool = True       # train only the new head first
    image_size: int = 224
    batch_size: int = 32
    epochs: int = 10
    lr: float = 1e-3
    weight_decay: float = 1e-4
    label_smoothing: float = 0.0
    patience: int = 3                  # early stopping: epochs without improvement
    subset: int | None = None          # use only this many training images (smoke tests)
    seed: int = 42
    num_workers: int = 0
    mean: tuple[float, float, float] = IMAGENET_MEAN
    std: tuple[float, float, float] = IMAGENET_STD
    augment: dict = field(default_factory=lambda: {
        "horizontal_flip": True,
        "random_resized_crop_scale": [0.7, 1.0],
        "color_jitter": 0.2,
        "rotation_degrees": 10,
    })

    def to_dict(self) -> dict:
        d = asdict(self)
        d["mean"], d["std"] = list(self.mean), list(self.std)
        return d


def load_config(path: str | Path, **overrides) -> Config:
    """Read a YAML config. Unknown keys are an error, so typos do not pass silently."""
    raw = yaml.safe_load(Path(path).read_text()) or {}
    raw.update({k: v for k, v in overrides.items() if v is not None})
    known = {f.name for f in fields(Config)}
    unknown = set(raw) - known
    if unknown:
        raise ValueError(f"Unknown config keys in {path}: {sorted(unknown)}")
    for key in ("mean", "std"):
        if key in raw:
            raw[key] = tuple(raw[key])
    return Config(**raw)
