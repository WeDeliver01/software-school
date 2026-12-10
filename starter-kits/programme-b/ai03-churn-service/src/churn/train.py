"""Train the churn model: python -m churn.train

TODO:
1. Build training snapshots: for each month from 2025-01-01 to 2026-01-01,
   features as of that month and labels for that month.
2. Hold out 2026-02-01 as the validation month (time-based split, never random).
3. Compare the baseline, logistic regression and a tree-based model with
   time-series cross-validation. Track every run in MLflow (params, metrics,
   precision at 500, the model and the data period).
4. Refit the chosen model on all snapshots up to 2026-02-01 and save the
   pipeline with joblib to models/model.joblib, with a model_version string.
"""

from __future__ import annotations


def main() -> None:
    raise NotImplementedError("Training is not built yet: see the TODO list above.")


if __name__ == "__main__":
    main()
