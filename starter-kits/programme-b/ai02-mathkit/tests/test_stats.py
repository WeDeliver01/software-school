import numpy as np
from numpy.testing import assert_allclose

from mathkit.stats import bootstrap_ci, describe


def test_describe_matches_numpy():
    values = np.arange(1, 101, dtype=float)
    d = describe(values)
    assert_allclose(d["mean"], 50.5)
    assert_allclose(d["median"], 50.5)
    assert_allclose(d["p95"], np.percentile(values, 95))
    assert_allclose(d["iqr"], np.percentile(values, 75) - np.percentile(values, 25))


def test_bootstrap_ci_contains_the_mean():
    rng = np.random.default_rng(3)
    values = rng.normal(10, 2, size=400)
    low, high = bootstrap_ci(values, np.mean, n=1000, alpha=0.05, seed=1)
    assert low < values.mean() < high
    assert 0.2 < high - low < 0.6
