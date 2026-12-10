"""Vector basics. Accept anything array-like; return floats or NumPy arrays."""

from __future__ import annotations

import numpy as np
from numpy.typing import ArrayLike


def _as_vector(v: ArrayLike, name: str = "v") -> np.ndarray:
    arr = np.asarray(v, dtype=float)
    if arr.ndim != 1 or arr.size == 0:
        raise ValueError(f"{name} must be a non-empty 1-D vector, got shape {arr.shape}")
    return arr


def dot(a: ArrayLike, b: ArrayLike) -> float:
    """Dot product of two vectors of the same length."""
    a, b = _as_vector(a, "a"), _as_vector(b, "b")
    if a.shape != b.shape:
        raise ValueError(f"shapes {a.shape} and {b.shape} do not match")
    return float(np.sum(a * b))


def norm(v: ArrayLike) -> float:
    """Euclidean (L2) length of v."""
    raise NotImplementedError


def normalise(v: ArrayLike) -> np.ndarray:
    """v divided by its length. Raise ValueError for a zero vector."""
    raise NotImplementedError
