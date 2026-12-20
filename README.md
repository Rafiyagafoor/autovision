# AutoVision AI

Recognises the main vehicle part or view in a photo, e.g. `Exterior / Front Left Door - 98.5% confidence - Detected`.
Left/right always means the car's own left/right (from the driver's seat).

26 labels: front, rear, left side and right side views, 18 exterior parts (doors, bumpers, hood,
trunk, lights, mirrors, wheels), interior, dashboard, engine bay and unknown/non-vehicle.

Current results: 87.8% on 115 test images, about 0.2 s per image on CPU. See `REPORT.md`.

## Features

- upload a photo, use the camera, or upload a batch and export the results as CSV
- shows label, confidence and status, and asks for another photo when unsure
- outlines all detected parts in the photo
- warnings for blurry, dark, overexposed or small photos
- confirm or correct a result (saved to `data/corrections.jsonl`)
- REST API (`api.py`)
- works offline with the trained model; Gemini is only an optional fallback

## Setup

Python 3.10+

```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

On Windows, if torch fails with `WinError 1114`, use the CPU build:

```
pip install torch==2.5.1 torchvision==0.20.1 --index-url https://download.pytorch.org/whl/cpu
```

For the Gemini fallback (optional), copy `.env.example` to `.env` and add your key.

Put the model files in `models/`:
- `cls_best_v2.pt` - classifier, YOLO11m-cls (from `notebooks/train_classifier_v2_colab.ipynb`)
- `cls_best.pt` - earlier, smaller classifier (from `notebooks/train_classifier_colab.ipynb`)
- `best.pt` - part detector for the parts view (from `notebooks/train_yolo_colab.ipynb`)

## Running

```
streamlit run app.py          # app on http://localhost:8501
uvicorn api:app --port 8000   # API, docs on /docs
python eval/run_eval.py       # evaluation
```

`RECOGNIZER` in `.env` can be `cls` (default if a classifier is in `models/`), `hybrid`, `cv` or `gemini`.

## Training

Upload `notebooks/train_classifier_v2_colab.ipynb` to Colab, pick a GPU runtime and run all cells.
It downloads the datasets, builds the 26-class training set, trains the model and downloads
the model plus an evaluation set.

## Files

```
app.py              Streamlit app
api.py              REST API
engine.py           picks which recognizer to use
cls_recognizer.py   classifier
cv_recognizer.py    part detector + parts overlay
recognizer.py       Gemini fallback
quality.py          image quality checks
labels.py           label list
eval/run_eval.py    evaluation script
notebooks/          training notebooks
```
