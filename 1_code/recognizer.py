# Gemini fallback
import io
import json
import os
import time

from dotenv import load_dotenv
from PIL import Image, ImageOps
from google import genai
from google.genai import types

from labels import ALL_LABELS, UNKNOWN, display_category, normalize_label

load_dotenv()

MODEL = os.getenv("GEMINI_MODEL", "gemini-flash-latest")
CONFIDENCE_THRESHOLD = float(os.getenv("CONFIDENCE_THRESHOLD", "0.70"))
MAX_SIDE = int(os.getenv("MAX_IMAGE_SIDE", "768"))
MAX_RETRIES = 2

PROMPT = f"""You are an expert vehicle inspector. Identify the ONE main vehicle part or
view that the photo is about.

Allowed labels (answer with exactly one, copied verbatim):
{json.dumps(ALL_LABELS)}

LEFT / RIGHT RULE - always use the VEHICLE'S OWN left and right, as seen by a
person seated inside the vehicle facing forward. NOT the camera's left/right.
Work it out step by step:
1. Decide whether you are looking at the FRONT or the REAR of the vehicle.
   Front clues: headlights, grille, front badge, windscreen wipers, hood.
   Rear clues: taillights, rear number plate, exhaust, trunk/tailgate, rear wiper.
2. Looking at the FRONT: the vehicle's LEFT is on the IMAGE RIGHT.
   Looking at the REAR:  the vehicle's LEFT is on the IMAGE LEFT.
3. Side of the vehicle: if the vehicle's front points to the IMAGE LEFT you see
   its RIGHT side; if the front points to the IMAGE RIGHT you see its LEFT side.
4. Front vs rear door: the front door is next to the front wheel and the side
   mirror; the rear door is next to the rear wheel. Front wheel = the wheel
   under the hood/engine end.
5. Steering-wheel position does NOT change left/right.

Choosing between a whole view and a part:
- If most of the vehicle is visible from straight front/rear/side, use a
  "... View" label.
- If one part fills most of the frame, use that part's label.
- Inside the cabin: "Dashboard" if the dashboard/instrument cluster is the
  main subject, otherwise "Interior". Engine compartment = "Engine Bay".
- No vehicle in the photo (or a toy, drawing, bicycle, etc.) = "{UNKNOWN}".

If you cannot tell the part or which side it is on, set "unclear" to true and
give a low confidence.

Reply with JSON only:
{{"reasoning": "<one short sentence with the clues you used>",
  "label": "<one allowed label>",
  "confidence": <number 0 to 1>,
  "unclear": <true|false>}}"""

_client = None
_thinking_supported = True


def _get_client():
    global _client
    if _client is None:
        key = os.getenv("GEMINI_API_KEY")
        if not key:
            raise RuntimeError("GEMINI_API_KEY is missing. Add it to your .env file.")
        _client = genai.Client(api_key=key,
                               http_options=types.HttpOptions(timeout=int(os.getenv("GEMINI_TIMEOUT_MS", "15000"))))
    return _client


def prepare_image(image_bytes: bytes) -> tuple[bytes, Image.Image]:
    try:
        img = Image.open(io.BytesIO(image_bytes))
        img = ImageOps.exif_transpose(img).convert("RGB")
    except Exception as exc:
        raise ValueError("This file is not a valid image (use JPG, PNG or WEBP).") from exc
    original = img.copy()
    img.thumbnail((MAX_SIDE, MAX_SIDE))
    buf = io.BytesIO()
    img.save(buf, "JPEG", quality=85)
    return buf.getvalue(), original


def _call_model(jpeg: bytes):
    global _thinking_supported
    config_kwargs = dict(response_mime_type="application/json", temperature=0)
    if _thinking_supported:
        # thinking off = much faster
        config_kwargs["thinking_config"] = types.ThinkingConfig(thinking_budget=0)
    try:
        return _get_client().models.generate_content(
            model=MODEL,
            contents=[types.Part.from_bytes(data=jpeg, mime_type="image/jpeg"), PROMPT],
            config=types.GenerateContentConfig(**config_kwargs),
        )
    except Exception as exc:
        if _thinking_supported and "thinking" in str(exc).lower():
            _thinking_supported = False   # model doesn't accept that setting; retry without it
            return _call_model(jpeg)
        raise


def _parse(text: str) -> dict:
    text = (text or "").strip()
    if text.startswith("```"):
        text = text.strip("`").removeprefix("json").strip()
    start, end = text.find("{"), text.rfind("}")
    return json.loads(text[start:end + 1])


def predict(image_bytes: bytes) -> dict:
    t0 = time.perf_counter()
    jpeg, _ = prepare_image(image_bytes)

    last_error, data, response = None, None, None
    for attempt in range(MAX_RETRIES + 1):
        try:
            response = _call_model(jpeg)
            data = _parse(response.text)
            break
        except (json.JSONDecodeError, ValueError) as exc:
            last_error = exc                       # bad JSON -> just retry
        except Exception as exc:
            last_error = exc
            if "429" in str(exc) or "RESOURCE_EXHAUSTED" in str(exc):
                time.sleep(4 * (attempt + 1))      # rate limited -> back off
    if data is None:
        raise RuntimeError(f"Recognition failed: {last_error}")

    label = normalize_label(str(data.get("label", "")))
    try:
        confidence = max(0.0, min(1.0, float(data.get("confidence", 0))))
    except (TypeError, ValueError):
        confidence = 0.0
    unclear = bool(data.get("unclear")) or confidence < CONFIDENCE_THRESHOLD

    usage = getattr(response, "usage_metadata", None)
    return {
        "category": display_category(label),
        "label": label,
        "confidence": round(confidence * 100, 1),
        "status": "Unclear" if unclear else "Detected",
        "message": ("Not sure about this one. Please take another photo that shows more "
                    "of the vehicle." if unclear else ""),
        "reasoning": data.get("reasoning", ""),
        "latency_s": round(time.perf_counter() - t0, 2),
        "input_tokens": getattr(usage, "prompt_token_count", None) if usage else None,
        "output_tokens": getattr(usage, "candidates_token_count", None) if usage else None,
        "model": MODEL,
    }
