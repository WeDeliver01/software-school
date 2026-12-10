"""Labels: did a customer active at as_of churn during the month starting at as_of?"""

from __future__ import annotations

import pandas as pd

from .data import Tables, active_customers


def churn_labels(t: Tables, as_of) -> pd.Series:
    as_of = pd.Timestamp(as_of)
    ids = active_customers(t, as_of)
    churned = set(t.churn.loc[t.churn["churn_month"] == as_of, "customer_id"])
    return pd.Series([int(c in churned) for c in ids], index=ids, name="churned")
