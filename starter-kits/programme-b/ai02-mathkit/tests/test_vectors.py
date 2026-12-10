import numpy as np
import pytest
from numpy.testing import assert_allclose

from mathkit.vectors import dot, norm, normalise


def test_dot_matches_numpy():
    rng = np.random.default_rng(0)
    a, b = rng.normal(size=50), rng.normal(size=50)
    assert_allclose(dot(a, b), np.dot(a, b), rtol=1e-12)


def test_dot_rejects_mismatched_shapes():
    with pytest.raises(ValueError):
        dot([1, 2, 3], [1, 2])


def test_norm_matches_numpy():
    """The provided failing test: implement norm() to make it pass."""
    rng = np.random.default_rng(1)
    v = rng.normal(size=384)
    assert_allclose(norm(v), np.linalg.norm(v), rtol=1e-12)


def test_normalise_has_unit_length():
    assert_allclose(np.linalg.norm(normalise([3.0, 4.0])), 1.0)


def test_normalise_zero_vector_raises():
    with pytest.raises(ValueError):
        normalise([0.0, 0.0, 0.0])
