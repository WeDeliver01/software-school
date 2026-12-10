"""The rule-based baseline your model must beat.

Score = support tickets in the 60 days before as_of, plus 2 if data use in the
last month fell by more than 30% against the previous three-month average,
plus 1 for prepaid customers. Ties are broken by customer ID.
"""

from __future__ import annotations

import pandas as pd

from .data import Tables, active_customers


def baseline_scores(t: Tables, as_of) -> pd.Series:
    as_of = pd.Timestamp(as_of)
    ids = active_customers(t, as_of)
    tickets = t.tickets[(t.tickets["created_on"] < as_of)
                        & (t.tickets["created_on"] >= as_of - pd.Timedelta(days=60))]
    n_tickets = tickets.groupby("customer_id").size().reindex(ids, fill_value=0)
    usage = t.usage[t.usage["month"] < as_of]
    last_month = as_of - pd.DateOffset(months=1)
    last = usage[usage["month"] == last_month].set_index("customer_id")["data_gb"]
    prior = usage[(usage["month"] < last_month)
                  & (usage["month"] >= last_month - pd.DateOffset(months=3))]
    prior_mean = prior.groupby("customer_id")["data_gb"].mean()
    drop = ((last / prior_mean) < 0.7).reindex(ids, fill_value=False)
    prepaid = t.customers.set_index("customer_id")["plan"].eq("prepaid").reindex(ids)
    return (n_tickets + 2 * drop.astype(int) + prepaid.astype(int)).rename("score")


def top_n(scores: pd.Series, n: int = 500) -> list[str]:
    ordered = scores.reset_index().sort_values(["score", "customer_id"], ascending=[False, True])
    return ordered["customer_id"].head(n).tolist()
