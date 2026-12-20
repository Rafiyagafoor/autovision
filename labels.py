# all labels the app can return

UNKNOWN = "Unknown / Non-vehicle"

CATEGORIES = {
    "Whole Vehicle": [
        "Front View", "Rear View", "Left Side View", "Right Side View",
    ],
    "Exterior": [
        "Front Left Door", "Front Right Door", "Rear Left Door", "Rear Right Door",
        "Front Bumper", "Rear Bumper", "Hood", "Trunk / Tailgate",
        "Left Headlight", "Right Headlight", "Left Taillight", "Right Taillight",
        "Left Side Mirror", "Right Side Mirror",
        "Front Left Wheel", "Front Right Wheel", "Rear Left Wheel", "Rear Right Wheel",
    ],
    "Other": ["Interior", "Dashboard", "Engine Bay"],
    "Unrelated": [UNKNOWN],
}

ALL_LABELS = [label for labels in CATEGORIES.values() for label in labels]
LABEL_TO_CATEGORY = {label: cat for cat, labels in CATEGORIES.items() for label in labels}
_LOWER = {label.lower(): label for label in ALL_LABELS}


def normalize_label(text: str) -> str:
    if not text:
        return UNKNOWN
    key = " ".join(text.strip().split()).lower()
    if key in _LOWER:
        return _LOWER[key]
    key2 = key.replace(" / ", "/").replace("/", " / ")
    return _LOWER.get(key2, UNKNOWN)


def display_category(label: str) -> str:
    cat = LABEL_TO_CATEGORY.get(label, "Unrelated")
    return {"Whole Vehicle": "Whole vehicle", "Other": "Other areas",
            "Unrelated": "Unrelated photo"}.get(cat, cat)
