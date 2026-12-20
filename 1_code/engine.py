# picks the recognizer based on RECOGNIZER in .env (cls / hybrid / cv / gemini)
# if not set: cls if the classifier exists, else hybrid, else gemini
import os

from dotenv import load_dotenv

from labels import LABEL_TO_CATEGORY, UNKNOWN

load_dotenv()

GEMINI_ONLY_CATEGORIES = {"Other", "Unrelated"}   # Interior, Dashboard, Engine Bay, Non-vehicle


def mode() -> str:
    m = os.getenv("RECOGNIZER", "").lower()
    if m in ("cls", "cv", "gemini", "hybrid"):
        return m
    if any(os.path.exists(p) for p in (os.getenv("CLS_MODEL_PATH", ""), "models/cls_best_v2.pt", "models/cls_best.pt")):
        return "cls"
    if os.path.exists(os.getenv("CV_MODEL_PATH", "models/best.pt")):
        return "hybrid"
    return "gemini"


def _gemini(image_bytes):
    from recognizer import predict as gemini_predict
    return gemini_predict(image_bytes)


def predict(image_bytes: bytes) -> dict:
    m = mode()
    if m == "gemini":
        r = _gemini(image_bytes)
        r["engine"] = "gemini"
        return r

    if m == "cls":
        from cls_recognizer import predict as cls_predict
        r = cls_predict(image_bytes)
        r["engine"] = "classifier"
        # classifier has no interior/dashboard/engine data -> ask gemini, but keep
        # the classifier's answer for exterior labels
        if r["label"] == UNKNOWN or r["confidence"] < 50:
            try:
                g = _gemini(image_bytes)
            except Exception as exc:
                r["reasoning"] += f" (Gemini fallback unavailable: {exc})"
                return r
            if LABEL_TO_CATEGORY.get(g["label"]) in GEMINI_ONLY_CATEGORIES:
                g["latency_s"] = round(g["latency_s"] + r["latency_s"], 2)
                g["engine"] = "classifier → gemini fallback"
                return g
        return r

    from cv_recognizer import predict as cv_predict
    r = cv_predict(image_bytes)
    r["engine"] = "yolo"
    # only fall back to gemini when no exterior part was found
    if m == "hybrid" and r["label"] == UNKNOWN:
        try:
            g = _gemini(image_bytes)
        except Exception as exc:
            r["reasoning"] += f" (Gemini fallback failed: {exc})"
            return r
        g["latency_s"] = round(g["latency_s"] + r["latency_s"], 2)
        g["engine"] = "yolo → gemini fallback"
        g["reasoning"] = f"YOLO: {r['reasoning']}. Gemini: {g['reasoning']}"
        return g
    return r
