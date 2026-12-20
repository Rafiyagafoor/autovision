# 26-label classifier (YOLO11-cls), trained in notebooks/train_classifier_colab.ipynb
import io
import os
import re
import time

import numpy as np

from dotenv import load_dotenv
from PIL import Image, ImageOps

from labels import ALL_LABELS, UNKNOWN, display_category

load_dotenv()

CLS_MODEL_PATH = os.getenv("CLS_MODEL_PATH") or next(
    (p for p in ("models/cls_best_v2.pt", "models/cls_best.pt") if os.path.exists(p)), "models/cls_best.pt")
CONFIDENCE_THRESHOLD = float(os.getenv("CONFIDENCE_THRESHOLD", "0.70"))
USE_TTA = os.getenv("CLS_TTA", "1") == "1"
_slug = lambda label: re.sub(r"[^A-Za-z0-9]+", "_", label).strip("_")
_swap = lambda label: label.replace("Left", "#").replace("Right", "Left").replace("#", "Right")
_BY_SLUG = {re.sub(r"[^A-Za-z0-9]+", "_", label).strip("_"): label for label in ALL_LABELS}
_model = None


def available() -> bool:
    return os.path.exists(CLS_MODEL_PATH)


def _load():
    global _model
    if _model is None:
        from ultralytics import YOLO
        if not available():
            raise RuntimeError(f"Classifier not found at '{CLS_MODEL_PATH}'. Train it with "
                               "notebooks/train_classifier_colab.ipynb and copy cls_best.pt there.")
        _model = YOLO(CLS_MODEL_PATH)
    return _model


def predict(image_bytes: bytes) -> dict:
    t0 = time.perf_counter()
    try:
        img = ImageOps.exif_transpose(Image.open(io.BytesIO(image_bytes))).convert("RGB")
    except Exception as exc:
        raise ValueError("This file is not a valid image (use JPG, PNG or WEBP).") from exc

    model = _load()
    if USE_TTA:
        # also score the mirrored image (left/right swapped) and average
        r, rm = model.predict([img, ImageOps.mirror(img)], verbose=False)
        names = r.names
        p = r.probs.data.cpu().numpy().astype(float)
        pm = rm.probs.data.cpu().numpy().astype(float)
        index = {n: i for i, n in names.items()}
        mapped = np.zeros_like(p)
        for i, n in names.items():
            label_i = _BY_SLUG.get(n)
            j = index.get(_slug(_swap(label_i))) if label_i else None
            mapped[j if j is not None else i] += pm[i]
        p = (p + mapped) / 2
    else:
        r = model.predict(img, verbose=False)[0]
        names, p = r.names, r.probs.data.cpu().numpy().astype(float)
    order = np.argsort(-p)
    label = _BY_SLUG.get(names[int(order[0])], UNKNOWN)
    conf = float(p[order[0]])
    alternatives = ", ".join(
        f"{_BY_SLUG.get(names[int(i)], names[int(i)])} {p[i] * 100:.0f}%" for i in order[1:3])
    unclear = conf < CONFIDENCE_THRESHOLD
    return {
        "category": display_category(label),
        "label": label,
        "confidence": round(conf * 100, 1),
        "status": "Unclear" if unclear else "Detected",
        "message": ("Not sure about this one. Please take another photo that shows more "
                    "of the vehicle." if unclear else ""),
        "reasoning": f"Next most likely: {alternatives}",
        "latency_s": round(time.perf_counter() - t0, 2),
        "input_tokens": None, "output_tokens": None,
        "model": "YOLO11s-cls",
    }
