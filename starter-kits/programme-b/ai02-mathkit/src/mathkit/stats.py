"""Descriptive statistics and bootstrap confidence intervals."""

from __future__ import annotations

from typing import Callable

import numpy as np
from numpy.typing import ArrayLike


def describe(values: ArrayLike) -> dict[str, float]:
    """Return {"mean", "median", "p95", "iqr"}. Percentiles use NumPy's default
    (linear) method. Raise ValueError for an empty input."""
    raise NotImplementedError


def bootstrap_ci(values: ArrayLike, metric: Callable[[np.ndarray], float] = np.mean,
                 n: int = 2000, alpha: float = 0.05,
                 seed: int | None = None) -> tuple[float, float]:
    """Percentile bootstrap confidence interval for metric(values) with
    coverage 1 - alpha. Resample with replacement n times."""
    raise NotImplementedError
