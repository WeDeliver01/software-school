# AI 03 project: churn prediction service

Build a churn prediction service for a mobile network provider: time-correct features, a tracked and registered model, a FastAPI service, an idempotent weekly batch job, drift monitoring and a model card. The full brief is in AI 03, section 5.

## Get started

```bash
python -m venv .venv && source .venv/bin/activate
make setup
make test
```

Some public tests fail at first. Then work through `features.py`, `train.py`, `api.py`, `batch.py` and `monitor.py`, in that order.

| Target | What it does | Status in the starter |
|---|---|---|
| `make setup` | Installs the package and dependencies | Works |
| `make train` | Builds features, trains, logs to MLflow, saves `models/model.joblib` | Stub |
| `make test` | Runs the tests | Works |
| `make serve` | Starts the API on port 8000 | `/health` only |
| `make batch` | Writes the weekly top 500 to `outputs/` | Stub |
| `make monitor` | Prints the drift report | Stub |

Use a SQLite MLflow backend, for example `mlflow.set_tracking_uri("sqlite:///mlflow.db")`, and view runs with `mlflow ui --backend-store-uri sqlite:///mlflow.db`.

## Data

All data is synthetic. Files in `data/`, compressed CSV:

| File | One row per | Columns |
|---|---|---|
| `customers.csv.gz` | customer | `customer_id`, `signup_date`, `plan` (prepaid or contract), `contract_end`, `age_band`, `province`, `monthly_fee` |
| `usage_monthly.csv.gz` | customer per month while active | `month`, `voice_minutes`, `data_gb`, `recharges`, `spend_rand` |
| `support_tickets.csv.gz` | ticket | `ticket_id`, `customer_id`, `created_on`, `category`, `days_to_resolve` |
| `churn_outcomes.csv.gz` | churned customer | `customer_id`, `churn_month` (the month in which they left) |

History runs from October 2024 to February 2026. The prediction month is March 2026: its usage and outcomes are not provided. The assessors hold the March outcomes.

## Leakage

Features for a prediction date `as_of` may use only records dated before `as_of`. Usage for a month is known only once the month has ended, so the last usage month you may use for `as_of = 2026-03-01` is February 2026. Split by time, never at random. The hidden leakage test deletes every record on or after `as_of` and checks that `build_features` returns exactly the same table.

## Contracts the hidden tests use

- `churn.features.build_features(tables, as_of)`: one row per customer in `active_customers(tables, as_of)`, indexed by `customer_id`.
- `churn.api:app`: `GET /health` and `POST /predict` as documented in `api.py`. Invalid input returns 422, an unknown customer 404.
- `python -m churn.batch --as-of 2026-03-01 --out DIR`: writes `DIR/contact_list_2026-03-01.csv` with 500 rows and the columns `rank, customer_id, probability, model_version, run_id, scored_at`. Running it twice gives the same 500 customers and no duplicates.
- `churn.monitor.psi` and `churn.monitor.drift_report` as documented in `monitor.py`, with a threshold of 0.2.
- `make setup train` works from a clean clone.

## How it is assessed

- Hidden month: precision at 500 for March 2026, from your batch output, must beat the rule-based baseline in `baseline.py`.
- Leakage, API contract, batch idempotency and a drifted sample for the monitor.
- The rubric in AI 03, section 6, including your model card (`docs/model_card.md`) with results by age band and province, and a one-page summary for the retention manager.
