"""Gradients and gradient descent."""

from __future__ import annotations

from typing import Callable

import numpy as np
from numpy.typing import ArrayLike


def numeric_gradient(f: Callable[[np.ndarray], float], x: ArrayLike, eps: float = 1e-6) -> np.ndarray:
    """Central-difference estimate of the gradient of f at x."""
    raise NotImplementedError


def gradient_descent(loss: Callable[[np.ndarray], float], grad: Callable[[np.ndarray], np.ndarray],
                     x0: ArrayLike, lr: float = 0.1, steps: int = 1000,
                     tol: float = 1e-10) -> tuple[np.ndarray, list[float]]:
    """Minimise loss from x0. Stop after `steps` updates or when the loss changes
    by less than tol. Return (x, history), where history holds the loss before
    the first update and after every update."""
    raise NotImplementedError
