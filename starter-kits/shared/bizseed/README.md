# bizseed

Synthetic data for the three fictional businesses used throughout the course:

| Key | Business | Kind | City | Branches |
|---|---|---|---|---|
| `hardware` | Mthembu Hardware | hardware store | Durban | Main, Pinetown |
| `catering` | Mokoena Catering | catering company | Johannesburg | Kitchen |
| `clothing` | Naidoo Threads | clothing retailer | Cape Town | Shop, Online |

Every person, business, number and address is invented. Email addresses use the reserved `example.test` domain, so nothing can reach a real inbox.

The generator is deterministic: the same seed and options always produce the same records, so every student, test and demonstration sees the same data. It needs only the Python standard library (Python 3.10 or later).

## Quick start

```bash
pip install ./starter-kits/shared/bizseed
bizseed --out data
```

Or, without installing:

```bash
PYTHONPATH=starter-kits/shared/bizseed python -m bizseed --out data
```

This writes:

| Path | Contents |
|---|---|
| `data/csv/*.csv` | One CSV file per table |
| `data/bizseed.sqlite` | A SQLite database with the full schema and constraints |
| `data/postgres/schema.sql`, `data.sql` | PostgreSQL schema and data; load schema first |
| `data/documents/<business>/*.md`, `*.html` | Policies and procedures with access levels, plus `manifest.json` |
| `data/messages/support_messages.jsonl` | Customer support messages that refer to real records |
| `data/manifest.json` | Seed, options and row counts |

Load into PostgreSQL:

```bash
psql "$DATABASE_URL" -v ON_ERROR_STOP=1 -f data/postgres/schema.sql -f data/postgres/data.sql
```

## Options

| Option | Default | Meaning |
|---|---|---|
| `--seed` | 42 | Random seed |
| `--as-of` | 2026-03-31 | The simulated "today": overdue invoices and stock counts are calculated at this date |
| `--months` | 15 | Months of history before `--as-of` |
| `--businesses` | all three | For example `hardware,catering` |
| `--formats` | all | Subset of `csv,sqlite,postgres,documents,messages` |
| `--scenarios` | practice scenarios | JSON file of planted problems |
| `--no-scenarios` | off | Generate clean data with nothing planted |
| `--answers` | none | Write a JSON description of every planted problem |

## Tables

`businesses`, `staff`, `suppliers`, `products`, `customers`, `sales`, `sale_lines`, `invoices`, `payments`, `stock_movements`, `delivery_notes`, `stock_counts`, `expenses` and `support_messages`. The full schema is in [`bizseed/schema.sql`](bizseed/schema.sql).

Conventions:

- Money is stored in integer cents of South African rand. Prices include 15% VAT; `vat_cents` is the VAT portion.
- Stock is never overwritten. Every change is a row in `stock_movements`, and the stock on hand for a product at a branch is the sum of its movements. `stock_counts` holds the end-of-period physical count beside the system quantity.
- Invoices are created for account sales only. `paid_cents` always equals the sum of the invoice's payments.
- Codes follow the lessons: customers `C-101`, products `SKU-778` (hardware), `CAT-101` (catering) and `NT-2001` (clothing), invoices `INV-2026-0417`, suppliers `SUP-01`.
- Staff have an `access_level` of `owner`, `manager`, `payroll` or `staff`. Documents have an `access_level` of `all_staff`, `managers` or `payroll`.

## Planted problems

The practice scenarios in [`bizseed/scenarios/practice.json`](bizseed/scenarios/practice.json) plant the problems the lessons talk about, so demonstrations and exercises have something real to find:

| Type | Example in the practice data |
|---|---|
| `misrouted_delivery` | SKU-778 recorded as received at Main, but the delivery note was signed at Pinetown |
| `shrinkage` | Unexplained stock loss at one branch |
| `missing_supplier` | A product with no supplier record |
| `below_reorder` | Items left below their reorder level with no delivery pending |
| `duplicate_expense`, `outlier_expense` | Expenses an anomaly review should flag |
| `duplicate_customer` | Near-duplicate customer records for data cleaning |
| `late_fee_invoices` | Always reported: invoices that qualify for a late fee under the business's payment terms policy |

Run with `--answers answers.json` to see exactly what was planted. Assessments use different, private scenario files with the same format, so finding the practice problems by reading this file will not help in an assessment.

## Languages

Support messages are in English. Cases in isiZulu, isiXhosa, Afrikaans, Sesotho and other languages must be written or checked by fluent speakers, as AI 09 Lesson 02 explains. They are not machine generated here.

## Tests

```bash
pip install pytest
python -m pytest starter-kits/shared/bizseed/tests
```
