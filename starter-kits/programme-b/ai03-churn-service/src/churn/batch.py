"""Weekly batch scoring: python -m churn.batch --as-of 2026-03-01

Writes outputs/contact_list_<as_of>.csv with exactly 500 rows and the columns
rank, customer_id, probability, model_version, run_id, scored_at.
Running it twice for the same as_of must produce the same 500 rows and must
not append duplicates. TODO: implement.
"""

from __future__ import annotations

import argparse


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--as-of", required=True)
    ap.add_argument("--out", default="outputs")
    ap.parse_args(argv)
    raise NotImplementedError


if __name__ == "__main__":
    raise SystemExit(main())
