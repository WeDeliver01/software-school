import numpy as np
from numpy.testing import assert_allclose

from mathkit.similarity import cosine_similarity, top_k_similar


def test_cosine_of_vectors():
    assert_allclose(cosine_similarity([1, 0], [0, 1]), 0.0, atol=1e-12)
    assert_allclose(cosine_similarity([1, 2], [2, 4]), 1.0)


def test_top_k_returns_best_first():
    matrix = np.array([[1, 0], [0, 1], [1, 1], [-1, 0]], dtype=float)
    idx, scores = top_k_similar([1, 0.1], matrix, k=2)
    assert list(idx) == [0, 2]
    assert scores[0] >= scores[1]
