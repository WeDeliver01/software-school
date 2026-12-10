"""Procedural stand-in images for the six categories.

These are NOT product photos. They are simple drawings (a book spine, a
T-shirt, a screen, a chair, a mug, a toy block) on varied backgrounds, made
so that the whole pipeline can be built, tested and run in CI before, or
without, the licensed photo dataset. A model trained on them tells you
nothing about real products; use them for smoke tests only.
"""

from __future__ import annotations

import random
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

from .labels import CATEGORIES

SPLITS = {"train": 0.7, "val": 0.15, "test": 0.15}


def _colour(rng: random.Random, lo: int = 0, hi: int = 255) -> tuple[int, int, int]:
    return tuple(rng.randint(lo, hi) for _ in range(3))


def _background(rng: random.Random, size: int, hard: bool) -> Image.Image:
    img = Image.new("RGB", (size, size), _colour(rng, 170, 255))
    d = ImageDraw.Draw(img)
    if rng.random() < (0.6 if hard else 0.3):  # a table edge or shelf line
        y = rng.randint(size // 2, size - 1)
        d.rectangle([0, y, size, size], fill=_colour(rng, 120, 220))
    if hard:  # clutter: small unrelated marks
        for _ in range(rng.randint(1, 4)):
            x, y, r = rng.randint(0, size), rng.randint(0, size), rng.randint(2, size // 12)
            d.ellipse([x - r, y - r, x + r, y + r], fill=_colour(rng, 90, 250))
    return img


def _draw(cat: str, d: ImageDraw.ImageDraw, rng: random.Random, cx: float, cy: float, s: float) -> None:
    c = _colour(rng, 0, 200)
    if cat == "books":
        n = rng.randint(2, 5)
        w = s * 0.9 / n
        for i in range(n):
            h = s * rng.uniform(0.7, 1.0)
            x0 = cx - s * 0.45 + i * w
            d.rectangle([x0, cy + s / 2 - h, x0 + w * 0.9, cy + s / 2], fill=_colour(rng, 0, 200), outline=(20, 20, 20))
            d.line([x0 + 1, cy + s / 2 - h * 0.8, x0 + w * 0.8, cy + s / 2 - h * 0.8], fill=(240, 240, 240), width=1)
    elif cat == "clothing":
        pts = [(cx - s * 0.2, cy - s * 0.45), (cx - s * 0.5, cy - s * 0.25), (cx - s * 0.38, cy - s * 0.05),
               (cx - s * 0.28, cy - s * 0.15), (cx - s * 0.28, cy + s * 0.5), (cx + s * 0.28, cy + s * 0.5),
               (cx + s * 0.28, cy - s * 0.15), (cx + s * 0.38, cy - s * 0.05), (cx + s * 0.5, cy - s * 0.25),
               (cx + s * 0.2, cy - s * 0.45), (cx, cy - s * 0.35)]
        d.polygon(pts, fill=c, outline=(30, 30, 30))
    elif cat == "electronics":
        d.rounded_rectangle([cx - s * 0.5, cy - s * 0.35, cx + s * 0.5, cy + s * 0.3], radius=s * 0.04, fill=(25, 25, 30))
        d.rectangle([cx - s * 0.44, cy - s * 0.29, cx + s * 0.44, cy + s * 0.24], fill=_colour(rng, 40, 160))
        if rng.random() < 0.5:
            d.rectangle([cx - s * 0.08, cy + s * 0.3, cx + s * 0.08, cy + s * 0.45], fill=(25, 25, 30))
    elif cat == "furniture":
        wood = _colour(rng, 60, 170)
        d.rectangle([cx - s * 0.35, cy - s * 0.5, cx + s * 0.35, cy - s * 0.38], fill=wood)
        d.rectangle([cx - s * 0.35, cy - s * 0.5, cx - s * 0.27, cy + s * 0.05], fill=wood)
        d.rectangle([cx - s * 0.4, cy, cx + s * 0.4, cy + s * 0.1], fill=wood)
        for x in (cx - s * 0.37, cx + s * 0.31):
            d.rectangle([x, cy + s * 0.1, x + s * 0.06, cy + s * 0.5], fill=wood)
    elif cat == "kitchenware":
        r = s * 0.35
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=c, outline=(40, 40, 40), width=2)
        d.ellipse([cx - r * 0.6, cy - r * 0.6, cx + r * 0.6, cy + r * 0.6], fill=_colour(rng, 200, 255))
        d.rounded_rectangle([cx + r * 0.9, cy - s * 0.06, cx + s * 0.55, cy + s * 0.06], radius=3, fill=(40, 40, 40))
    elif cat == "toys":
        for _ in range(rng.randint(3, 5)):
            r = s * rng.uniform(0.1, 0.2)
            x, y = cx + rng.uniform(-s * 0.3, s * 0.3), cy + rng.uniform(-s * 0.3, s * 0.3)
            shape = rng.choice(["star", "circle", "triangle"])
            col = rng.choice([(230, 30, 30), (30, 120, 230), (250, 200, 0), (40, 170, 60)])
            if shape == "circle":
                d.ellipse([x - r, y - r, x + r, y + r], fill=col)
            elif shape == "triangle":
                d.polygon([(x, y - r), (x - r, y + r), (x + r, y + r)], fill=col)
            else:
                d.regular_polygon((x, y, r), 5, rotation=rng.randint(0, 72), fill=col)
    else:
        raise ValueError(cat)


def make_image(cat: str, rng: random.Random, size: int = 96, hard: bool = False) -> Image.Image:
    img = _background(rng, size, hard)
    d = ImageDraw.Draw(img)
    s = size * rng.uniform(0.5, 0.8 if hard else 0.75)
    jitter = size * (0.18 if hard else 0.1)
    cx, cy = size / 2 + rng.uniform(-jitter, jitter), size / 2 + rng.uniform(-jitter, jitter)
    _draw(cat, d, rng, cx, cy, s)
    if hard:
        img = img.rotate(rng.uniform(-15, 15), fillcolor=_colour(rng, 170, 255))
    if rng.random() < (0.5 if hard else 0.2):
        img = img.filter(ImageFilter.GaussianBlur(rng.uniform(0.3, 1.2)))
    return img


def generate(out_dir: str | Path, per_class: int = 100, seed: int = 0, size: int = 96,
             hard: float = 0.5, splits: dict[str, float] | None = SPLITS) -> Path:
    """Write images to out_dir/<split>/<category>/<name>.jpg, or out_dir/<category>/ if splits is None.

    hard is the share of images drawn with clutter, rotation and blur.
    """
    out = Path(out_dir)
    rng = random.Random(seed)
    for cat in CATEGORIES:
        names = [f"{cat}_{i:04d}.jpg" for i in range(per_class)]
        if splits:
            n_train = int(per_class * splits["train"])
            n_val = int(per_class * splits["val"])
            parts = {"train": names[:n_train], "val": names[n_train:n_train + n_val], "test": names[n_train + n_val:]}
        else:
            parts = {"": names}
        for split, files in parts.items():
            folder = out / split / cat if split else out / cat
            folder.mkdir(parents=True, exist_ok=True)
            for name in files:
                make_image(cat, rng, size, rng.random() < hard).save(folder / name, quality=90)
    return out
