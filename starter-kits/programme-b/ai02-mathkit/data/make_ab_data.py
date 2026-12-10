"""Regenerate chatbot_ab_test.csv (deterministic). python data/make_ab_data.py"""

import csv
from datetime import datetime, timedelta
from pathlib import Path

import numpy as np

rng = np.random.default_rng(20260301)
start = datetime(2026, 3, 2, 7, 0)
rows = []
for i in range(2400):
    started = start + timedelta(minutes=float(rng.uniform(0, 14 * 24 * 60)))
    if not 7 <= started.hour < 21:
        started = started.replace(hour=int(rng.integers(7, 21)))
    variant = "A" if rng.random() < 0.5 else "B"
    p = 0.66 if variant == "A" else 0.715
    resolved = rng.random() < p
    base = 3.9 if resolved else 2.4
    rating = int(np.clip(round(rng.normal(base, 0.9)), 1, 5)) if rng.random() < 0.55 else ""
    tokens = int(rng.lognormal(np.log(1800 if variant == "A" else 2150), 0.35))
    rows.append({"conversation_id": f"CONV-{i + 1:05d}", "variant": variant,
                 "started_at": started.isoformat(timespec="minutes"),
                 "resolved": "yes" if resolved else "no", "rating": rating,
                 "tokens_used": tokens})
rows.sort(key=lambda r: r["started_at"])
out = Path(__file__).with_name("chatbot_ab_test.csv")
with open(out, "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0]))
    w.writeheader()
    w.writerows(rows)
print(f"wrote {len(rows)} rows to {out}")
