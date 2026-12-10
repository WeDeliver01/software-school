"""FastAPI inference service.

    MODEL_DIR=models/<run> uvicorn --factory classifier.service.app:create_app --port 8000

MODEL_DIR must hold model.onnx and model.json (written by classifier.export).
Out of the box it points at models/placeholder, an untrained network that
lets you see the structure working. Its answers are meaningless.

This module imports no PyTorch, so the serving image stays small.
"""

from __future__ import annotations

import json
import os
from pathlib import Path

import numpy as np
import onnxruntime as ort
from fastapi import FastAPI, File, UploadFile

from ..preprocess import load_image, softmax, to_array


class Classifier:
    def __init__(self, model_dir: Path):
        self.info = json.loads((model_dir / "model.json").read_text())
        self.session = ort.InferenceSession(str(model_dir / "model.onnx"), providers=["CPUExecutionProvider"])
        self.input_name = self.session.get_inputs()[0].name
        self.categories = self.info["categories"]

    def predict(self, data: bytes) -> dict:
        img = load_image(data)
        x = to_array(img, self.info["image_size"], self.info["mean"], self.info["std"])
        probs = softmax(self.session.run(None, {self.input_name: x})[0])[0]
        # TODO: return the full response:
        #   {"category", "confidence", "review", "model_version",
        #    "top": [{"category", "probability"}, ...]}   top 3, highest first
        # "review" is true when confidence is below info["review_threshold"].
        return {"category": self.categories[int(np.argmax(probs))]}


def create_app(model_dir: str | Path | None = None) -> FastAPI:
    model_dir = Path(model_dir or os.environ.get("MODEL_DIR", "models/placeholder"))
    clf = Classifier(model_dir)  # loaded once, at startup, not per request
    app = FastAPI(title="Product image classifier")

    @app.get("/health")
    def health() -> dict:
        # TODO: include the model version.
        return {"status": "ok"}

    @app.post("/predict")
    async def predict(file: UploadFile = File(...)) -> dict:
        # TODO: validate the upload before decoding it:
        #   - only image/jpeg, image/png and image/webp: otherwise 415
        #   - larger than 10 MB: 413
        #   - empty, or bytes that do not decode as an image: 422
        data = await file.read()
        return clf.predict(data)

    return app
