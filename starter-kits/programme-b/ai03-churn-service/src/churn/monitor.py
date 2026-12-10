"""Drift monitoring: python -m churn.monitor

psi(expected, actual, bins=10): population stability index of a numeric
feature, with bin edges taken from the quantiles of expected.
drift_report(reference, current, threshold=0.2): DataFrame with columns
feature, psi, drifted (bool) for every numeric column the two share.
"""

from __future__ import annotations

import numpy as np
import pandas as pd


def psi(expected, actual, bins: int = 10) -> float:
    raise NotImplementedError


def drift_report(reference: pd.DataFrame, current: pd.DataFrame, threshold: float = 0.2) -> pd.DataFrame:
    raise NotImplementedError
