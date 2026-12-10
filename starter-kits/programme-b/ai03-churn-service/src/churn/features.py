"""Time-correct features. Read the README section on leakage before you start.

build_features(t, as_of) must return one row per customer in
active_customers(t, as_of), indexed by customer_id, using ONLY records dated
before as_of. The hidden leakage test deletes every record on or after as_of
and checks that your features do not change.
"""

from __future__ import annotations

import pandas as pd

from .data import Tables, active_customers


def build_features(t: Tables, as_of) -> pd.DataFrame:
    as_of = pd.Timestamp(as_of)
    ids = active_customers(t, as_of)
    customers = t.customers.set_index("customer_id").loc[ids]
    features = pd.DataFrame(index=ids)
    features["tenure_days"] = (as_of - customers["signup_date"]).dt.days
    features["plan"] = customers["plan"]
    # TODO: contract months remaining, age band, province, monthly fee
    # TODO: usage in the last month and the three months before, and the trend
    # TODO: support tickets in the last 30, 60 and 90 days, by category
    return features
