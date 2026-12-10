"""Fetch the product photo dataset and arrange it into train, val and test folders.

    python scripts/download_data.py               # licensed dataset (URL from dataset.json or DATASET_URL)
    python scripts/download_data.py --synthetic   # procedural stand-in images for smoke tests and CI

The result is always data/images/{train,val,test}/<category>/*.jpg.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import random
import shutil
import sys
import urllib.request
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from classifier.labels import CATEGORIES  # noqa: E402
from classifier.synthetic import generate  # noqa: E402

IMAGE_SUFFIXES = {".jpg", ".jpeg", ".png", ".webp"}


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def safe_extract(archive: Path, dest: Path) -> None:
    """Extract a zip, refusing any member that would land outside dest."""
    dest = dest.resolve()
    with zipfile.ZipFile(archive) as zf:
        for member in zf.namelist():
            target = (dest / member).resolve()
            if not target.is_relative_to(dest):
                raise SystemExit(f"Refusing unsafe path in archive: {member}")
        zf.extractall(dest)


def find_category_root(raw: Path) -> Path:
    """Return the folder that holds the category (or split) folders."""
    for folder in [raw, *sorted(p for p in raw.rglob("*") if p.is_dir())]:
        names = {p.name for p in folder.iterdir() if p.is_dir()}
        if set(CATEGORIES) <= names or {"train", "val", "test"} <= names:
            return folder
    raise SystemExit(f"Could not find the category folders {CATEGORIES} in {raw}")


def arrange(root: Path, out: Path, split: dict) -> None:
    if out.exists():
        shutil.rmtree(out)
    if (root / "train").is_dir():
        shutil.copytree(root, out)
        return
    rng = random.Random(split.get("seed", 42))
    for cat in CATEGORIES:
        files = sorted(p for p in (root / cat).iterdir() if p.suffix.lower() in IMAGE_SUFFIXES)
        rng.shuffle(files)
        n_train, n_val = int(len(files) * split["train"]), int(len(files) * split["val"])
        parts = {"train": files[:n_train], "val": files[n_train:n_train + n_val], "test": files[n_train + n_val:]}
        for name, part in parts.items():
            dest = out / name / cat
            dest.mkdir(parents=True, exist_ok=True)
            for f in part:
                shutil.copy2(f, dest / f.name)


def download(meta: dict, out: Path) -> None:
    url = os.environ.get("DATASET_URL") or meta.get("url")
    expected = os.environ.get("DATASET_SHA256") or meta.get("sha256")
    if not url:
        raise SystemExit(
            "No dataset URL. The course team issues it with the project brief: put it in "
            "scripts/dataset.json or set DATASET_URL. To work before then, use --synthetic.")
    raw = ROOT / "data" / "raw"
    raw.mkdir(parents=True, exist_ok=True)
    archive = raw / "dataset.zip"
    if not archive.exists():
        print(f"Downloading {url}")
        urllib.request.urlretrieve(url, archive)
    if expected:
        actual = sha256(archive)
        if actual != expected:
            archive.unlink()
            raise SystemExit(f"Checksum mismatch: expected {expected}, got {actual}. The file was removed.")
    else:
        print("Warning: no checksum given, so the download was not verified.")
    extracted = raw / "extracted"
    if extracted.exists():
        shutil.rmtree(extracted)
    safe_extract(archive, extracted)
    arrange(find_category_root(extracted), out, meta["split"])


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--synthetic", action="store_true", help="generate procedural stand-in images")
    ap.add_argument("--per-class", type=int, default=300, help="synthetic images per category")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--out", default=str(ROOT / "data" / "images"))
    args = ap.parse_args(argv)
    out = Path(args.out)
    if args.synthetic:
        if out.exists():
            shutil.rmtree(out)
        generate(out, per_class=args.per_class, seed=args.seed)
    else:
        download(json.loads((ROOT / "scripts" / "dataset.json").read_text()), out)
    for split in ("train", "val", "test"):
        counts = {c: len(list((out / split / c).glob("*"))) for c in CATEGORIES}
        print(f"{split:5s} {sum(counts.values()):6d}  " + "  ".join(f"{c}={n}" for c, n in counts.items()))


if __name__ == "__main__":
    main()
