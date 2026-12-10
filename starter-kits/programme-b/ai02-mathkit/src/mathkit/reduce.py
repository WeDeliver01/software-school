"""Principal component analysis."""

from __future__ import annotations

import numpy as np
from numpy.typing import ArrayLike


def pca(X: ArrayLike, k: int) -> tuple[np.ndarray, np.ndarray]:
    """Return (components, explained_variance_ratio).

    components has shape (k, d): unit-length rows, ordered by variance explained.
    explained_variance_ratio has shape (k,). Centre X first. Raise ValueError
    unless 1 <= k <= min(n_samples, n_features)."""
    raise NotImplementedError
