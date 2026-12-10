"""Build models/placeholder: an untrained network in the exported format.

The service loads it until you export your own model, so you can see the
API working end to end on day one. Its predictions are random.

    python scripts/make_placeholder.py
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import torch
from torch import nn

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from classifier.config import IMAGENET_MEAN, IMAGENET_STD  # noqa: E402
from classifier.labels import CATEGORIES  # noqa: E402

SIZE = 64


def main() -> None:
    torch.manual_seed(0)
    model = nn.Sequential(nn.Conv2d(3, 8, 3, stride=4), nn.ReLU(), nn.AdaptiveAvgPool2d(1),
                          nn.Flatten(), nn.Linear(8, len(CATEGORIES))).eval()
    out = ROOT / "models" / "placeholder"
    out.mkdir(parents=True, exist_ok=True)
    batch = torch.export.Dim("batch", min=1, max=256)
    torch.onnx.export(model, (torch.randn(1, 3, SIZE, SIZE),), out / "model.onnx",
                      input_names=["image"], output_names=["logits"],
                      dynamic_shapes={"input": {0: batch}}, opset_version=18, dynamo=True,
                      external_data=False)
    info = {"model_version": "placeholder-untrained", "arch": "placeholder", "image_size": SIZE,
            "mean": list(IMAGENET_MEAN), "std": list(IMAGENET_STD), "categories": CATEGORIES,
            "review_threshold": 0.5}
    (out / "model.json").write_text(json.dumps(info, indent=2) + "\n")
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
