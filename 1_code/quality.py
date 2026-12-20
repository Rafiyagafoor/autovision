# basic image checks before running the model
import cv2
import numpy as np
from PIL import Image

BLUR_THRESHOLD = 60.0     # Laplacian variance below this = blurry
DARK_THRESHOLD = 40       # mean brightness (0-255)
BRIGHT_THRESHOLD = 225
MIN_SIDE = 224            # pixels


def check_quality(img: Image.Image) -> list[str]:
    warnings = []
    w, h = img.size
    if min(w, h) < MIN_SIDE:
        warnings.append(f"Low resolution ({w}x{h}). Use a photo at least {MIN_SIDE}px on each side.")

    gray = cv2.cvtColor(np.array(img.convert("RGB")), cv2.COLOR_RGB2GRAY)
    if cv2.Laplacian(gray, cv2.CV_64F).var() < BLUR_THRESHOLD:
        warnings.append("The photo looks blurry. Hold the camera steady and retake it.")
    brightness = float(gray.mean())
    if brightness < DARK_THRESHOLD:
        warnings.append("The photo is very dark. Try more light or turn on the flash.")
    elif brightness > BRIGHT_THRESHOLD:
        warnings.append("The photo is overexposed. Avoid shooting into direct sunlight.")
    return warnings
