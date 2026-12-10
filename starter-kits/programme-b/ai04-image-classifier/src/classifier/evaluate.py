"""Evaluate a trained run on one split.

    python -m classifier.evaluate models/<run> --split test
"""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path

import numpy as np
import torch
from torchvision import datasets

from .data import EvalTransform
from .labels import CATEGORIES
from .model import load_checkpoint


@torch.no_grad()
def predict_folder(model, folder: Path, image_size: int, mean, std, batch_size: int = 64):
    """Run the model over an ImageFolder split with EvalTransform.

    Return (probs, labels, paths): probs is (N, 6) softmax probabilities,
    labels is (N,) true class indices, paths the image file paths in order.
    Raise ValueError if the folder's classes are not CATEGORIES.
    """
    raise NotImplementedError("TODO: predict_folder")


def metrics(probs: np.ndarray, labels: np.ndarray) -> dict:
    """Return {"n", "accuracy", "per_class", "confusion_matrix"}.

    per_class maps each category to {"precision", "recall", "support"}.
    confusion_matrix is a 6 x 6 list of lists: rows are true classes,
    columns are predicted classes, in CATEGORIES order.
    """
    raise NotImplementedError("TODO: metrics")


def plot_confusion(cm, path: Path, title: str) -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    cm = np.asarray(cm)
    fig, ax = plt.subplots(figsize=(6.5, 5.5))
    ax.imshow(cm, cmap="Blues")
    ax.set_xticks(range(len(CATEGORIES)), CATEGORIES, rotation=45, ha="right")
    ax.set_yticks(range(len(CATEGORIES)), CATEGORIES)
    ax.set_xlabel("Predicted")
    ax.set_ylabel("True")
    ax.set_title(title)
    for i in range(cm.shape[0]):
        for j in range(cm.shape[1]):
            ax.text(j, i, cm[i, j], ha="center", va="center",
                    color="white" if cm[i, j] > cm.max() / 2 else "black")
    fig.tight_layout()
    fig.savefig(path, dpi=120)
    plt.close(fig)


def evaluate(run_dir: str | Path, split: str = "test", data_dir: str | Path = "data/images") -> dict:
    """Evaluate run_dir/model.pt on data_dir/split and write, in run_dir:

      evaluation_<split>.json   the metrics() result plus "split"
      confusion_<split>.png     plot_confusion() of the confusion matrix
      predictions_<split>.csv   path, label, predicted, confidence, correct (for error analysis)

    Return the metrics dict. Use the test split once, at the end.
    """
    raise NotImplementedError("TODO: evaluate")


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("run_dir")
    ap.add_argument("--split", default="val", choices=["train", "val", "test"])
    ap.add_argument("--data-dir", default="data/images")
    args = ap.parse_args(argv)
    r = evaluate(args.run_dir, args.split, args.data_dir)
    print(f"{args.split}: accuracy {r['accuracy']:.4f} on {r['n']} images")
    for cat, m in r["per_class"].items():
        print(f"  {cat:12s} precision {m['precision']:.3f}  recall {m['recall']:.3f}  n={m['support']}")


if __name__ == "__main__":
    main()
