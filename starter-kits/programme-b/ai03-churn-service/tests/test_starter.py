"""Public tests. Add your own: the brief asks for at least 20, covering
features, the pipeline, the API and the batch job."""

import numpy as np
import pandas as pd
import pytest
from fastapi.testclient import TestClient

from churn.api import app
from churn.baseline import baseline_scores, top_n
from churn.data import active_customers, load
from churn.features import build_features
from churn.labels import churn_labels
from churn.monitor import psi

AS_OF = pd.Timestamp("2026-02-01")


@pytest.fixture(scope="module")
def tables():
    return load()


def test_active_customers_excludes_past_churners(tables):
    ids = set(active_customers(tables, AS_OF))
    gone = set(tables.churn.loc[tables.churn["churn_month"] < AS_OF, "customer_id"])
    assert ids and not ids & gone


def test_labels_are_binary_and_rare(tables):
    y = churn_labels(tables, AS_OF)
    assert set(y.unique()) <= {0, 1}
    assert 0.005 < y.mean() < 0.06


def test_baseline_gives_500_customers(tables):
    chosen = top_n(baseline_scores(tables, AS_OF), 500)
    assert len(chosen) == len(set(chosen)) == 500


def test_features_one_row_per_active_customer(tables):
    X = build_features(tables, AS_OF)
    assert X.index.equals(active_customers(tables, AS_OF))
    assert X.shape[1] >= 10, "Add more features: see the TODOs in features.py"


def test_health():
    assert TestClient(app).get("/health").status_code == 200


def test_psi_is_zero_for_identical_and_large_for_shifted():
    rng = np.random.default_rng(0)
    a = rng.normal(size=5000)
    assert psi(a, a) == pytest.approx(0, abs=1e-9)
    assert psi(a, a + 1.5) > 0.2
