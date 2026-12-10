import numpy as np
from numpy.testing import assert_allclose

from mathkit.optim import gradient_descent, numeric_gradient


def quadratic(x):
    return float((x[0] - 3) ** 2 + 2 * (x[1] + 1) ** 2)


def quadratic_grad(x):
    return np.array([2 * (x[0] - 3), 4 * (x[1] + 1)])


def test_gradient_check():
    """A gradient check: the analytic gradient must match the numeric estimate."""
    x = np.array([0.5, 2.0])
    assert_allclose(numeric_gradient(quadratic, x), quadratic_grad(x), rtol=1e-5)


def test_gradient_descent_finds_minimum():
    x, history = gradient_descent(quadratic, quadratic_grad, [0.0, 0.0], lr=0.1, steps=500)
    assert_allclose(x, [3.0, -1.0], atol=1e-4)
    assert history[0] > history[-1]
    assert all(b <= a + 1e-12 for a, b in zip(history, history[1:]))
