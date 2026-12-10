"""Training loop with early stopping and an experiment log.

    python -m classifier.train --config configs/baseline.yaml [--run-name NAME]
"""

from __future__ import annotations

import argparse
import random

import numpy as np
import torch

from .config import Config, load_config


def seed_everything(seed: int) -> None:
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)


def train(cfg: Config) -> dict:
    """Train one run and save it. This is the heart of the project.

    Requirements (the automated tests check these):
      - seed everything from cfg.seed; build loaders with data.make_loaders
        and the model with model.build_model;
      - optimise only parameters that require grad; use cfg.lr,
        cfg.weight_decay and cfg.label_smoothing;
      - after each epoch, evaluate on the validation loader in eval mode
        without gradients;
      - early stopping: keep the weights from the epoch with the best
        validation accuracy, and stop once cfg.patience epochs in a row have
        not improved on it;
      - write to cfg.output_dir/cfg.run_name/:
          model.pt     torch.save({"state_dict": best_weights, "meta": meta}), where meta has
                       arch, image_size, mean, std, categories, run_name, best_epoch, val_accuracy
          history.csv  one row per epoch: epoch, train_loss, train_acc, val_loss, val_acc
          config.yaml  the config used (cfg.to_dict())
      - append one row to cfg.output_dir/runs.csv, your experiment log;
      - return {"run_dir", "best_val_accuracy", "best_epoch", "epochs_run", "history"}.
    You may also log to MLflow or TensorBoard.
    """
    raise NotImplementedError("TODO: training loop")


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", required=True)
    ap.add_argument("--run-name")
    args = ap.parse_args(argv)
    cfg = load_config(args.config, run_name=args.run_name)
    result = train(cfg)
    print(f"best val accuracy {result['best_val_accuracy']:.4f} at epoch {result['best_epoch']}; saved to {result['run_dir']}")


if __name__ == "__main__":
    main()
