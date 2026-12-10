"""Cosine similarity and nearest-neighbour search. Vectorise: no Python loops over rows."""

from __future__ import annotations

import numpy as np
from numpy.typing import ArrayLike


def cosine_similarity(a: ArrayLike, b: ArrayLike) -> float | np.ndarray:
    """Cosine similarity.

    Two 1-D vectors give a float. A (n, d) matrix and a (m, d) matrix give an
    (n, m) matrix, like sklearn.metrics.pairwise.cosine_similarity. Raise
    ValueError for zero vectors or mismatched dimensions."""
    raise NotImplementedError


def top_k_similar(query: ArrayLike, matrix: ArrayLike, k: int) -> tuple[np.ndarray, np.ndarray]:
    """Return (indices, scores) of the k rows of matrix most similar to query,
    highest score first. Raise ValueError unless 1 <= k <= number of rows.
    Must handle 100,000 rows of 384 dimensions quickly."""
    raise NotImplementedError
