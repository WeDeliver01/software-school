"""Linear and logistic regression trained with batch gradient descent.

Both models: fit(X, y) returns self; coef_ and intercept_ hold the learned
parameters; loss_history_ holds the training loss after each epoch (mean squared
error for linear regression, mean log loss for logistic regression).
"""

from __future__ import annotations

import numpy as np
from numpy.typing import ArrayLike


class LinearRegressionGD:
    def __init__(self, lr: float = 0.1, epochs: int = 2000) -> None:
        self.lr = lr
        self.epochs = epochs

    def fit(self, X: ArrayLike, y: ArrayLike) -> "LinearRegressionGD":
        raise NotImplementedError

    def predict(self, X: ArrayLike) -> np.ndarray:
        raise NotImplementedError


class LogisticRegressionGD:
    def __init__(self, lr: float = 0.1, epochs: int = 3000) -> None:
        self.lr = lr
        self.epochs = epochs

    def fit(self, X: ArrayLike, y: ArrayLike) -> "LogisticRegressionGD":
        raise NotImplementedError

    def predict_proba(self, X: ArrayLike) -> np.ndarray:
        """Probability of class 1 for each row, shape (n,)."""
        raise NotImplementedError

    def predict(self, X: ArrayLike, threshold: float = 0.5) -> np.ndarray:
        raise NotImplementedError
