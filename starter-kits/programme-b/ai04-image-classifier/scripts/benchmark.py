"""Measure end-to-end latency of the /predict endpoint.

    python scripts/benchmark.py --model-dir models/<run> [--requests 200]
    python scripts/benchmark.py --url http://localhost:8000 [--requests 200]

Without --url the app runs in-process (FastAPI TestClient), which measures
decoding, preprocessing, inference and response building. With --url it
measures a running service, including the network. Either way it sends real
JPEG images from data/images/test, warms up first and reports p50, p95 and p99.
"""

from __future__ import annotations

import argparse
import itertools
import statistics
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--model-dir", default="models/placeholder")
    ap.add_argument("--url")
    ap.add_argument("--images", default="data/images/test")
    ap.add_argument("--requests", type=int, default=200)
    ap.add_argument("--warmup", type=int, default=10)
    args = ap.parse_args(argv)

    files = sorted(p for p in Path(args.images).rglob("*") if p.suffix.lower() in {".jpg", ".jpeg", ".png"})
    if not files:
        raise SystemExit(f"No images under {args.images}; run scripts/download_data.py first.")
    payloads = [(p.name, p.read_bytes(), "image/png" if p.suffix.lower() == ".png" else "image/jpeg") for p in files]

    if args.url:
        import httpx
        client = httpx.Client(base_url=args.url, timeout=10)
    else:
        from fastapi.testclient import TestClient

        from classifier.service.app import create_app
        client = TestClient(create_app(args.model_dir))

    timings = []
    for i, payload in enumerate(itertools.islice(itertools.cycle(payloads), args.warmup + args.requests)):
        start = time.perf_counter()
        r = client.post("/predict", files={"file": payload})
        elapsed = (time.perf_counter() - start) * 1000
        r.raise_for_status()
        if i >= args.warmup:
            timings.append(elapsed)
    p50, p95, p99 = np.percentile(timings, [50, 95, 99])
    print(f"{len(timings)} requests: mean {statistics.mean(timings):.1f} ms, "
          f"p50 {p50:.1f} ms, p95 {p95:.1f} ms, p99 {p99:.1f} ms (target: p95 under 150 ms)")


if __name__ == "__main__":
    main()
