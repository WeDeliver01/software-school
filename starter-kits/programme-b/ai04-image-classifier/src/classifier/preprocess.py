"""Image preprocessing shared by evaluation, export checks and the service.

Training-time augmentation lives in data.py. Everything that runs at
inference time goes through to_array() so that the PyTorch model, the ONNX
model and the API see exactly the same numbers for the same photo.
"""

from __future__ import annotations

import io

import numpy as np
from PIL import Image, UnidentifiedImageError

MAX_PIXELS = 40_000_000  # refuse decompression bombs


class InvalidImage(ValueError):
    """Raised when bytes cannot be decoded as a usable image."""


def load_image(data: bytes) -> Image.Image:
    """Decode bytes into an RGB PIL image, or raise InvalidImage."""
    try:
        img = Image.open(io.BytesIO(data))
        if img.width * img.height > MAX_PIXELS:
            raise InvalidImage("image is too large")
        img.load()
    except (UnidentifiedImageError, OSError, Image.DecompressionBombError) as exc:
        raise InvalidImage(f"could not decode image: {exc}") from exc
    return img.convert("RGB")


def to_array(img: Image.Image, image_size: int, mean, std) -> np.ndarray:
    """Resize to a square, scale to [0, 1], normalise and return (1, 3, H, W) float32."""
    img = img.convert("RGB").resize((image_size, image_size), Image.BILINEAR)
    arr = np.asarray(img, dtype=np.float32) / 255.0
    arr = (arr - np.asarray(mean, dtype=np.float32)) / np.asarray(std, dtype=np.float32)
    return arr.transpose(2, 0, 1)[None].astype(np.float32)


def softmax(logits: np.ndarray) -> np.ndarray:
    z = logits - logits.max(axis=-1, keepdims=True)
    e = np.exp(z)
    return e / e.sum(axis=-1, keepdims=True)
