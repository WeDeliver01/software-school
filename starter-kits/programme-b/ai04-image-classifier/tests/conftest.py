"""Shared fixtures: a small synthetic dataset and a smoke-trained run, built once per test session."""

from __future__ import annotations

import io
from pathlib import Path

import pytest
from PIL import Image

from classifier.config import load_config
from classifier.synthetic import generate

KIT = Path(__file__).resolve().parents[1]


@pytest.fixture(scope="session")
def dataset(tmp_path_factory) -> Path:
    """data_dir with train/val/test, 20 images per category (14/3/3)."""
    return generate(tmp_path_factory.mktemp("data") / "images", per_class=20, seed=7, size=96)


@pytest.fixture(scope="session")
def smoke_cfg(dataset, tmp_path_factory):
    out = tmp_path_factory.mktemp("models")
    return load_config(KIT / "configs" / "smoke.yaml", data_dir=str(dataset), output_dir=str(out))


@pytest.fixture(scope="session")
def trained_run(smoke_cfg) -> Path:
    from classifier.train import train
    result = train(smoke_cfg)
    return Path(result["run_dir"])


@pytest.fixture(scope="session")
def sample_images(dataset) -> list[Path]:
    return sorted(dataset.rglob("*.jpg"))


def png_bytes(path: Path) -> bytes:
    buf = io.BytesIO()
    Image.open(path).save(buf, format="PNG")
    return buf.getvalue()
