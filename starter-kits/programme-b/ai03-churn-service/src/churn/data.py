"""Load the raw extracts. All dates are parsed; nothing is filtered here."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import pandas as pd

DATA_DIR = Path(__file__).resolve().parents[2] / "data"


@dataclass
class Tables:
    customers: pd.DataFrame
    usage: pd.DataFrame
    tickets: pd.DataFrame
    churn: pd.DataFrame


def load(data_dir: str | Path = DATA_DIR) -> Tables:
    d = Path(data_dir)
    customers = pd.read_csv(d / "customers.csv.gz", parse_dates=["signup_date", "contract_end"])
    usage = pd.read_csv(d / "usage_monthly.csv.gz", parse_dates=["month"])
    tickets = pd.read_csv(d / "support_tickets.csv.gz", parse_dates=["created_on"])
    churn = pd.read_csv(d / "churn_outcomes.csv.gz", parse_dates=["churn_month"])
    return Tables(customers, usage, tickets, churn)


def active_customers(t: Tables, as_of: pd.Timestamp) -> pd.Index:
    """Customers who signed up before as_of and had not churned before as_of."""
    as_of = pd.Timestamp(as_of)
    joined = t.customers.loc[t.customers["signup_date"] < as_of, "customer_id"]
    gone = t.churn.loc[t.churn["churn_month"] < as_of, "customer_id"]
    return pd.Index(sorted(set(joined) - set(gone)), name="customer_id")
