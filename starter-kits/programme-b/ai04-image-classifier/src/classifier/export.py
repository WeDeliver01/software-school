"""Export a trained run to ONNX, choose the review threshold and verify parity.

    python -m classifier.export models/<run> [--max-error 0.02]

Writes models/<run>/model.onnx and models/<run>/model.json.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
import onnxruntime as ort
import torch
from PIL import Image

from .evaluate import predict_folder
from .labels import CATEGORIES
from .model import load_checkpoint
from .preprocess import to_array
from .threshold import choose_threshold, review_stats


def export_onnx(run_dir: str | Path) -> Path:
    """Export run_dir/model.pt to run_dir/model.onnx and return the path.

    Contract: one input named "image" of shape (batch, 3, size, size), float32,
    with a dynamic batch dimension; one output named "logits" of shape (batch, 6).
    Put the model in eval mode before exporting (load_checkpoint does), or the
    exported graph will not match.
    """
    raise NotImplementedError("TODO: export_onnx")


def write_metadata(run_dir: str | Path, threshold: float, extra: dict | None = None) -> dict:
    run_dir = Path(run_dir)
    _, meta = load_checkpoint(run_dir)
    digest = hashlib.sha256((run_dir / "model.onnx").read_bytes()).hexdigest()[:10]
    info = {"model_version": f"{meta['run_name']}-{digest}", "arch": meta["arch"],
            "image_size": meta["image_size"], "mean": meta["mean"], "std": meta["std"],
            "categories": CATEGORIES, "review_threshold": round(float(threshold), 6), **(extra or {})}
    (run_dir / "model.json").write_text(json.dumps(info, indent=2))
    return info


def verify_onnx(run_dir: str | Path, images: list[Image.Image], atol: float = 1e-4) -> float:
    """Run the same images through PyTorch and ONNX Runtime.

    Preprocess with to_array, compare logits with
    numpy.testing.assert_allclose(actual, expected, atol=atol, rtol=1e-4)
    and return the maximum absolute difference.
    """
    raise NotImplementedError("TODO: verify_onnx")


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("run_dir")
    ap.add_argument("--data-dir", default="data/images")
    ap.add_argument("--max-error", type=float, default=0.02,
                    help="target error among auto-accepted validation images (keep a margin below the 3%% limit)")
    args = ap.parse_args(argv)
    run_dir = Path(args.run_dir)
    path = export_onnx(run_dir)
    model, meta = load_checkpoint(run_dir)
    probs, labels, paths = predict_folder(model, Path(args.data_dir) / "val", meta["image_size"], meta["mean"], meta["std"])
    conf, correct = probs.max(1), probs.argmax(1) == labels
    threshold = choose_threshold(conf, correct, args.max_error)
    stats = review_stats(conf, correct, threshold)
    info = write_metadata(run_dir, threshold, {"threshold_chosen_on": "val", "val_review_stats": stats})
    images = [Image.open(p).convert("RGB") for p in paths[:50]]
    diff = verify_onnx(run_dir, images)
    print(f"exported {path} ({info['model_version']})")
    print(f"review threshold {threshold:.4f}: val coverage {stats['coverage']:.3f}, accepted error {stats['accepted_error']:.4f}")
    print(f"ONNX parity on {len(images)} images: max abs difference {diff:.2e}")


if __name__ == "__main__":
    main()
