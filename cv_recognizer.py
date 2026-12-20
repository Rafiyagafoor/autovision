# part segmentation model (YOLO11n-seg on Carparts-seg)
# used for the rule-based recognizer and for outlining all parts in a photo
import io
import os
import time
from dataclasses import dataclass

from dotenv import load_dotenv
from PIL import Image, ImageDraw, ImageFont, ImageOps

from labels import UNKNOWN, display_category

load_dotenv()

MODEL_PATH = os.getenv("CV_MODEL_PATH", "models/best.pt")
COCO_MODEL = os.getenv("COCO_MODEL", "yolo11n.pt")
# vehicle = dataset uses the car's own left/right, mirrored = swap them
DATASET_LR = os.getenv("DATASET_LR_CONVENTION", "vehicle")
MIN_CONF = float(os.getenv("CV_MIN_CONF", "0.25"))
CONFIDENCE_THRESHOLD = float(os.getenv("CONFIDENCE_THRESHOLD", "0.70"))

VEHICLE_CLASSES = {"car", "truck", "bus"}

DIRECT = {
    "back_bumper": "Rear Bumper", "front_bumper": "Front Bumper", "hood": "Hood",
    "trunk": "Trunk / Tailgate", "tailgate": "Trunk / Tailgate",
    "front_left_door": "Front Left Door", "front_right_door": "Front Right Door",
    "back_left_door": "Rear Left Door", "back_right_door": "Rear Right Door",
    "front_left_light": "Left Headlight", "front_right_light": "Right Headlight",
    "back_left_light": "Left Taillight", "back_right_light": "Right Taillight",
    "left_mirror": "Left Side Mirror", "right_mirror": "Right Side Mirror",
}
NEEDS_SIDE = {"wheel", "front_door", "back_door", "front_light", "back_light"}
FRONT_PARTS = {"front_bumper", "front_left_light", "front_right_light", "front_light",
               "hood", "front_glass"}
BACK_PARTS = {"back_bumper", "back_left_light", "back_right_light", "back_light",
              "trunk", "tailgate", "back_glass"}
SIDE_PARTS = {"front_left_door", "front_right_door", "back_left_door", "back_right_door",
              "front_door", "back_door", "left_mirror", "right_mirror", "wheel"}

_parts_model = None
_coco_model = None


@dataclass
class Det:
    name: str
    conf: float
    cx: float      # 0-1, horizontal centre in the image
    area: float    # 0-1, fraction of the image covered
    box: tuple     # normalised x1, y1, x2, y2


def _canon(name: str) -> str:
    if DATASET_LR == "mirrored":
        return (name.replace("left", "__L__").replace("right", "left")
                    .replace("__L__", "right"))
    return name


def _load():
    global _parts_model, _coco_model
    if _parts_model is None:
        from ultralytics import YOLO
        if not os.path.exists(MODEL_PATH):
            raise RuntimeError(f"Trained model not found at '{MODEL_PATH}'. Train it with "
                               "notebooks/train_yolo_colab.ipynb and copy best.pt there.")
        _parts_model = YOLO(MODEL_PATH)
        _coco_model = YOLO(COCO_MODEL)   # downloads automatically the first time
    return _parts_model, _coco_model


def _part_dets(result) -> list[Det]:
    dets = []
    if result.boxes is None or len(result.boxes) == 0:
        return dets
    h, w = result.orig_shape
    boxes = result.boxes.xyxyn.cpu().numpy()
    confs = result.boxes.conf.cpu().numpy()
    classes = result.boxes.cls.cpu().numpy().astype(int)
    masks = result.masks.data.cpu().numpy() if result.masks is not None else None
    for i, (b, c, k) in enumerate(zip(boxes, confs, classes)):
        area = float(masks[i].mean()) if masks is not None else float((b[2] - b[0]) * (b[3] - b[1]))
        dets.append(Det(_canon(result.names[k]), float(c), float((b[0] + b[2]) / 2), area, tuple(b)))
    return dets


def _weighted_x(dets, names):
    sel = [d for d in dets if d.name in names]
    total = sum(d.area * d.conf for d in sel)
    return sum(d.cx * d.area * d.conf for d in sel) / total if total else None


def _side(dets):
    left = sum(d.area * d.conf for d in dets if "left" in d.name)
    right = sum(d.area * d.conf for d in dets if "right" in d.name)
    if left or right:
        return ("Left" if left > right else "Right"), max(left, right) / (left + right)
    fx, bx = _weighted_x(dets, FRONT_PARTS), _weighted_x(dets, BACK_PARTS)
    sx = _weighted_x(dets, SIDE_PARTS)
    if fx is not None and bx is not None and abs(fx - bx) > 0.1:
        front_on_left, cert = fx < bx, 0.75
    elif fx is not None and sx is not None and abs(fx - sx) > 0.1:
        front_on_left, cert = fx < sx, 0.7
    elif bx is not None and sx is not None and abs(bx - sx) > 0.1:
        front_on_left, cert = bx > sx, 0.7
    else:
        return None, 0.0
    # front on the image left = right side of the car
    return ("Right" if front_on_left else "Left"), cert


def _resolve_part(main: Det, dets: list[Det], car_cx: float):
    if main.name in DIRECT:
        return DIRECT[main.name], 1.0
    if main.name in ("front_light", "back_light"):
        # front view: car's left light is on the image right
        on_image_right = main.cx > car_cx
        if main.name == "front_light":
            return ("Left" if on_image_right else "Right") + " Headlight", 0.7
        return ("Right" if on_image_right else "Left") + " Taillight", 0.7
    side, s_cert = _side(dets)
    if side is None:
        return None, 0.0
    if main.name == "front_door":
        return f"Front {side} Door", s_cert
    if main.name == "back_door":
        return f"Rear {side} Door", s_cert
    if main.name == "wheel":
        fx, bx = _weighted_x(dets, FRONT_PARTS | {"front_door", "front_left_door", "front_right_door", "left_mirror", "right_mirror"}), \
                 _weighted_x(dets, BACK_PARTS | {"back_door", "back_left_door", "back_right_door"})
        if fx is None and bx is None:
            return None, 0.0
        if bx is None or (fx is not None and abs(main.cx - fx) < abs(main.cx - bx)):
            return f"Front {side} Wheel", s_cert * 0.85
        return f"Rear {side} Wheel", s_cert * 0.85
    return None, 0.0


def classify(img: Image.Image) -> dict:
    parts_model, coco_model = _load()
    coco = coco_model.predict(img, conf=0.3, verbose=False)[0]
    vehicles = [(b, float(c)) for b, c, k in zip(coco.boxes.xyxyn.cpu().numpy(),
                                                coco.boxes.conf.cpu().numpy(),
                                                coco.boxes.cls.cpu().numpy().astype(int))
                if coco.names[k] in VEHICLE_CLASSES]
    car_box, car_conf = max(vehicles, key=lambda v: (v[0][2] - v[0][0]) * (v[0][3] - v[0][1])) \
        if vehicles else (None, 0.0)

    dets = [d for d in _part_dets(parts_model.predict(img, conf=MIN_CONF, verbose=False)[0])
            if d.name != "object"]

    if not dets:
        if car_box is None:
            return {"label": UNKNOWN, "conf": 0.6, "unclear": True,
                    "reason": "No vehicle or vehicle part detected"}
        return {"label": UNKNOWN, "conf": 0.3, "unclear": True,
                "reason": "Vehicle found but no recognisable exterior part"}

    car_cx = (car_box[0] + car_box[2]) / 2 if car_box is not None else 0.5

    # whole car in frame -> view label
    if car_box is not None:
        car_area = (car_box[2] - car_box[0]) * (car_box[3] - car_box[1])
        edges = sum([car_box[0] < 0.02, car_box[1] < 0.02, car_box[2] > 0.98, car_box[3] > 0.98])
        kinds = {d.name for d in dets}
        if car_area >= 0.3 and edges == 0 and len(kinds) >= 5:
            f = sum(d.area for d in dets if d.name in FRONT_PARTS)
            b = sum(d.area for d in dets if d.name in BACK_PARTS)
            s = sum(d.area for d in dets if d.name in SIDE_PARTS)
            wheels = sum(d.name == "wheel" for d in dets)
            conf = car_conf * (sum(d.conf for d in dets) / len(dets)) ** 0.5
            if wheels >= 2 and s > max(f, b):
                side, cert = _side(dets)
                if side:
                    return {"label": f"{side} Side View", "conf": conf * cert ** 0.5, "unclear": False,
                            "reason": f"Whole vehicle, side parts dominate ({wheels} wheels)"}
            return {"label": "Front View" if f >= b else "Rear View", "conf": conf, "unclear": False,
                    "reason": "Whole vehicle, " + ("front" if f >= b else "rear") + " parts dominate"}

    usable = [d for d in dets if d.name in DIRECT or d.name in NEEDS_SIDE]
    if not usable:
        return {"label": UNKNOWN, "conf": 0.3, "unclear": True,
                "reason": "Only glass/unspecified parts visible"}
    def score(d):  # big, confident and near the centre of the photo = main part
        cy = (d.box[1] + d.box[3]) / 2
        off_centre = ((d.cx - 0.5) ** 2 + (cy - 0.5) ** 2) ** 0.5   # 0 = centre, ~0.7 = corner
        return d.area * d.conf * max(0.15, 1.0 - 1.4 * off_centre)
    centre_hits = [d for d in usable if d.conf >= 0.35
                   and d.box[0] <= 0.5 <= d.box[2] and d.box[1] <= 0.5 <= d.box[3]]
    if centre_hits:
        # smallest box under the centre (e.g. headlight rather than bumper)
        main = min(centre_hits, key=lambda d: (d.box[2] - d.box[0]) * (d.box[3] - d.box[1]) / d.conf)
    else:
        main = max(usable, key=score)
    label, certainty = _resolve_part(main, dets, car_cx)
    if label is None:
        return {"label": UNKNOWN, "conf": main.conf * 0.4, "unclear": True,
                "reason": f"Found '{main.name}' but can't tell which side or position"}
    return {"label": label, "conf": main.conf * certainty, "unclear": False,
            "reason": f"Main part '{main.name}' covers {main.area * 100:.0f}% of the photo"}


def predict(image_bytes: bytes) -> dict:
    t0 = time.perf_counter()
    try:
        img = ImageOps.exif_transpose(Image.open(io.BytesIO(image_bytes))).convert("RGB")
    except Exception as exc:
        raise ValueError("This file is not a valid image (use JPG, PNG or WEBP).") from exc
    r = classify(img)
    conf = max(0.0, min(1.0, r["conf"]))
    unclear = r["unclear"] or conf < CONFIDENCE_THRESHOLD
    return {
        "category": display_category(r["label"]),
        "label": r["label"],
        "confidence": round(conf * 100, 1),
        "status": "Unclear" if unclear else "Detected",
        "message": ("Not sure about this one. Please take another photo that shows more "
                    "of the vehicle." if unclear else ""),
        "reasoning": r["reason"],
        "latency_s": round(time.perf_counter() - t0, 2),
        "input_tokens": None, "output_tokens": None,
        "model": f"YOLO ({os.path.basename(MODEL_PATH)})",
    }


# multiple-part view
FRIENDLY = {"front_glass": "Windscreen", "back_glass": "Rear Window", "front_door": "Front Door",
            "back_door": "Rear Door", "front_light": "Headlight", "back_light": "Taillight",
            "wheel": "Wheel"}
PALETTE = [(99, 102, 241), (56, 189, 248), (34, 197, 94), (245, 158, 11), (239, 68, 68),
           (192, 132, 252), (20, 184, 166), (236, 72, 153)]


def _font(size):
    for name in ("arialbd.ttf", "arial.ttf", "DejaVuSans-Bold.ttf"):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    return ImageFont.load_default()


def detect_parts(image_bytes: bytes, min_conf: float = 0.35):
    # returns (parts, annotated image)
    img = ImageOps.exif_transpose(Image.open(io.BytesIO(image_bytes))).convert("RGB")
    parts_model, _ = _load()
    res = parts_model.predict(img, conf=min_conf, verbose=False)[0]
    dets = _part_dets(res)  # same order as masks
    polys = list(res.masks.xy) if res.masks is not None else [None] * len(dets)

    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    w, h = img.size
    font = _font(max(14, w // 45))
    found = []
    for det, poly in zip(dets, polys):
        if det.name == "object":
            continue
        label = None
        if det.name in DIRECT or det.name in NEEDS_SIDE:
            label, _ = _resolve_part(det, dets, 0.5)
        label = label or FRIENDLY.get(det.name, det.name.replace("_", " ").title())
        colour = PALETTE[len(found) % len(PALETTE)]
        x1, y1 = det.box[0] * w, det.box[1] * h
        if poly is not None and len(poly) >= 3:
            draw.polygon([tuple(p) for p in poly], fill=colour + (70,), outline=colour + (255,), width=3)
        else:
            draw.rectangle([x1, y1, det.box[2] * w, det.box[3] * h], outline=colour + (255,), width=3)
        text = f"{label} {det.conf * 100:.0f}%"
        tb = draw.textbbox((x1, y1), text, font=font)
        draw.rectangle([tb[0] - 4, tb[1] - 3, tb[2] + 4, tb[3] + 3], fill=colour + (230,))
        draw.text((x1, y1), text, fill=(255, 255, 255, 255), font=font)
        found.append({"label": label, "confidence": round(det.conf * 100, 1),
                      "colour": "#%02x%02x%02x" % colour})
    annotated = Image.alpha_composite(img.convert("RGBA"), layer).convert("RGB")
    found.sort(key=lambda p: -p["confidence"])
    return found, annotated
