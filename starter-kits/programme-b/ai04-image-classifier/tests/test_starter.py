"""Public tests. They fail on the starter by design: make them pass.

The marking platform runs further hidden tests: accuracy and the review
threshold on 600 hidden images, ONNX parity, latency and more API cases.
"""

from __future__ import annotations

import csv
import json
from pathlib import Path

import numpy as np
import pytest
import torch
from fastapi.testclient import TestClient
from PIL import Image

from classifier.config import load_config
from classifier.labels import CATEGORIES
from classifier.preprocess import to_array

from .conftest import KIT, png_bytes


# --- configuration and preprocessing -------------------------------------------------

@pytest.mark.parametrize("path", sorted((KIT / "configs").glob("*.yaml")), ids=lambda p: p.name)
def test_config_files_load(path):
    cfg = load_config(path)
    assert cfg.arch and cfg.image_size > 0 and cfg.epochs >= 1


def test_preprocess_shape_and_dtype(sample_images):
    arr = to_array(Image.open(sample_images[0]), 64, (0.5, 0.5, 0.5), (0.25, 0.25, 0.25))
    assert arr.shape == (1, 3, 64, 64) and arr.dtype == np.float32


# --- data pipeline --------------------------------------------------------------------

def test_train_transform_augments(smoke_cfg, sample_images):
    from classifier.data import build_transforms
    t = build_transforms(smoke_cfg, train=True)
    img = Image.open(sample_images[0]).convert("RGB")
    outs = [t(img) for _ in range(5)]
    assert all(isinstance(o, torch.Tensor) and o.shape == (3, 64, 64) and o.dtype == torch.float32 for o in outs)
    assert any(not torch.equal(outs[0], o) for o in outs[1:]), "training transform should be random"


def test_eval_transform_matches_service_preprocessing(smoke_cfg, sample_images):
    from classifier.data import build_transforms
    t = build_transforms(smoke_cfg, train=False)
    img = Image.open(sample_images[0]).convert("RGB")
    expected = to_array(img, smoke_cfg.image_size, smoke_cfg.mean, smoke_cfg.std)[0]
    np.testing.assert_allclose(t(img).numpy(), expected, atol=1e-6)


def test_loaders_subset_and_class_order(smoke_cfg):
    from classifier.data import make_loaders
    train_loader, val_loader = make_loaders(smoke_cfg)
    assert len(train_loader.dataset) == smoke_cfg.subset == 60
    assert len(val_loader.dataset) == 18
    x, y = next(iter(val_loader))
    assert x.shape[1:] == (3, 64, 64) and int(y.max()) < len(CATEGORIES)


# --- model ----------------------------------------------------------------------------

@pytest.mark.parametrize("arch", ["small_cnn", "mobilenet_v3_small", "resnet18"])
def test_build_model_output_shape(arch):
    from classifier.model import build_model
    model = build_model(arch, len(CATEGORIES), pretrained=False).eval()
    with torch.no_grad():
        assert model(torch.randn(2, 3, 64, 64)).shape == (2, len(CATEGORIES))


def test_freeze_backbone_trains_only_the_head():
    from classifier.model import build_model
    model = build_model("mobilenet_v3_small", len(CATEGORIES), pretrained=False, freeze_backbone=True)
    trainable = sum(p.numel() for p in model.parameters() if p.requires_grad)
    total = sum(p.numel() for p in model.parameters())
    assert 0 < trainable < total * 0.6


def test_unknown_arch_is_an_error():
    from classifier.model import build_model
    with pytest.raises(ValueError):
        build_model("not_a_model")


# --- training -------------------------------------------------------------------------

def test_smoke_training_one_epoch_on_60_images(trained_run, smoke_cfg):
    assert (trained_run / "model.pt").exists()
    with (trained_run / "history.csv").open() as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == 1 and {"train_loss", "val_acc"} <= set(rows[0])
    log = Path(smoke_cfg.output_dir) / "runs.csv"
    assert log.exists() and len(log.read_text().strip().splitlines()) >= 2


# --- threshold ------------------------------------------------------------------------

def test_choose_threshold():
    from classifier.threshold import choose_threshold
    conf = np.array([0.99, 0.95, 0.90, 0.80, 0.60, 0.50])
    correct = np.array([1, 1, 1, 0, 1, 0], dtype=bool)
    assert choose_threshold(conf, correct, max_error=0.03) == pytest.approx(0.90)
    assert choose_threshold(conf, correct, max_error=0.40) == pytest.approx(0.50)


def test_review_stats():
    from classifier.threshold import review_stats
    s = review_stats([0.9, 0.8, 0.7, 0.4], [1, 0, 1, 1], 0.75)
    assert s["coverage"] == pytest.approx(0.5)
    assert s["accepted_error"] == pytest.approx(0.5)
    assert s["review_rate"] == pytest.approx(0.5)


# --- evaluation and export ------------------------------------------------------------

def test_evaluate_writes_report(trained_run, dataset):
    from classifier.evaluate import evaluate
    r = evaluate(trained_run, "test", dataset)
    assert set(r["per_class"]) == set(CATEGORIES)
    cm = np.array(r["confusion_matrix"])
    assert cm.shape == (6, 6) and cm.sum() == r["n"] == 18
    assert (trained_run / "confusion_test.png").exists()
    assert json.loads((trained_run / "evaluation_test.json").read_text())["accuracy"] == r["accuracy"]


def test_onnx_export_matches_pytorch_on_50_images(trained_run, sample_images):
    from classifier.export import export_onnx, verify_onnx
    path = export_onnx(trained_run)
    assert path.exists()
    images = [Image.open(p).convert("RGB") for p in sample_images[:50]]
    assert verify_onnx(trained_run, images) < 1e-4


# --- API (runs against models/placeholder, so you can build it before training) -------

@pytest.fixture(scope="module")
def client():
    from classifier.service.app import create_app
    return TestClient(create_app(KIT / "models" / "placeholder"))


def test_health(client):
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok" and r.json()["model_version"] == "placeholder-untrained"


def test_predict_returns_required_fields(client, sample_images):
    r = client.post("/predict", files={"file": ("p.png", png_bytes(sample_images[0]), "image/png")})
    assert r.status_code == 200
    body = r.json()
    assert body["category"] in CATEGORIES
    assert 0.0 <= body["confidence"] <= 1.0
    assert isinstance(body["review"], bool)
    assert body["model_version"] == "placeholder-untrained"
    assert len(body["top"]) == 3 and body["top"][0]["category"] == body["category"]


def test_rejects_non_image_type(client):
    r = client.post("/predict", files={"file": ("notes.txt", b"hello", "text/plain")})
    assert r.status_code in (415, 422)


def test_rejects_corrupt_image(client):
    r = client.post("/predict", files={"file": ("broken.jpg", b"\xff\xd8 not really a jpeg", "image/jpeg")})
    assert r.status_code == 422
