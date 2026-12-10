"""Command line: python -m bizseed --out data"""

from __future__ import annotations

import argparse
import json
from datetime import date
from pathlib import Path

from . import Options, __version__, build_all
from .export import write_csv, write_documents, write_jsonl, write_postgres, write_sqlite
from .generate import PRACTICE_SCENARIOS

FORMATS = ("csv", "sqlite", "postgres", "documents", "messages")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="bizseed", description=__doc__)
    ap.add_argument("--out", type=Path, default=Path("data"), help="output folder")
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--as-of", type=date.fromisoformat, default=date(2026, 3, 31),
                    help="the simulated 'today' (YYYY-MM-DD)")
    ap.add_argument("--months", type=int, default=15, help="months of history")
    ap.add_argument("--businesses", default="hardware,catering,clothing")
    ap.add_argument("--formats", default=",".join(FORMATS),
                    help=f"comma-separated subset of {','.join(FORMATS)}")
    ap.add_argument("--scenarios", type=Path, default=PRACTICE_SCENARIOS,
                    help="scenario JSON file of planted problems")
    ap.add_argument("--no-scenarios", action="store_true", help="plant no problems")
    ap.add_argument("--answers", type=Path, help="also write the planted problems here")
    ap.add_argument("--version", action="version", version=__version__)
    args = ap.parse_args(argv)

    formats = {f.strip() for f in args.formats.split(",") if f.strip()}
    unknown = formats - set(FORMATS)
    if unknown:
        ap.error(f"unknown formats: {', '.join(sorted(unknown))}")
    opts = Options(seed=args.seed, as_of=args.as_of, months=args.months,
                   businesses=tuple(b.strip() for b in args.businesses.split(",")),
                   scenario_file=None if args.no_scenarios else args.scenarios)
    tables, answers, documents = build_all(opts)
    messages = tables["support_messages"]
    out: Path = args.out
    if "csv" in formats:
        write_csv(tables, out / "csv")
    if "sqlite" in formats:
        write_sqlite(tables, out / "bizseed.sqlite")
    if "postgres" in formats:
        write_postgres(tables, out / "postgres")
    if "documents" in formats:
        write_documents(documents, out / "documents")
    if "messages" in formats:
        write_jsonl(messages, out / "messages" / "support_messages.jsonl")
    if args.answers:
        args.answers.parent.mkdir(parents=True, exist_ok=True)
        args.answers.write_text(json.dumps(answers, indent=2) + "\n", encoding="utf-8")
    meta = {"bizseed_version": __version__, "seed": opts.seed, "as_of": opts.as_of.isoformat(),
            "months": opts.months, "businesses": list(opts.businesses),
            "scenarios": None if opts.scenario_file is None else Path(opts.scenario_file).name,
            "row_counts": {k: len(v) for k, v in tables.items()},
            "documents": len(documents)}
    out.mkdir(parents=True, exist_ok=True)
    (out / "manifest.json").write_text(json.dumps(meta, indent=2) + "\n", encoding="utf-8")
    print(f"bizseed {__version__}: wrote {', '.join(sorted(formats))} to {out}")
    for k, v in meta["row_counts"].items():
        print(f"  {k:18} {v:>7}")
    return 0
