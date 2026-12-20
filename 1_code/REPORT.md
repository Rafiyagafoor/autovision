# AutoVision AI - Report

## Results

Tested on 115 images from the dataset's test split (not used for training), up to 5 per label.
A prediction only counts as correct if the full label matches.

- Accuracy before corrections: 87.8% (101/115)
- Time per image on my laptop (CPU): median 0.22 s, average 0.32 s. 114 of 115 images were under 2 s;
  the first one takes longer because the model is loaded then.
- On the full test split in Colab (1,642 images) the model gets 88.5% top-1 and 98.7% top-5.

Speed is well within the target. Accuracy is below the 95% target - see the errors and next steps below.

Per-image results (expected, predicted, confidence, time) are in `eval/summary.md` and `eval/results.csv`.

| Category | Correct | Total |
|---|---|---|
| Exterior parts | 77 | 90 |
| Whole vehicle views | 19 | 20 |
| Non-vehicle | 5 | 5 |

## How it works

1. The photo is checked (valid image, rotation fixed) and run through simple quality checks:
   blur, too dark, overexposed, too small. Problems show up as warnings.
2. A YOLO11m-cls classifier predicts one of the 26 labels. I run it on the photo and on a
   mirrored copy, swap Left/Right in the mirrored scores and average the two. This helped with
   left/right mistakes.
3. If the result is Unknown or under 50% confidence, the photo goes to Gemini Flash. I only use its
   answer for interior, dashboard, engine bay or non-vehicle, since the classifier has no training
   data for the first three.
4. Under 70% confidence the app says it isn't sure and asks for another photo showing more of the car.
5. A second model (YOLO11n-seg) outlines all the parts it can find in the photo.
6. The user can confirm or correct the label. Corrections and images are saved in `data/` for retraining.

## Technology choices

Model: YOLO11m-cls from Ultralytics (about 10M parameters). It runs on a laptop CPU in about 0.2 s,
works offline and has no per-image cost. I first trained the smaller YOLO11s-cls (87.3% on the
Colab test split); the medium model trained for longer at 320 px got 88.5%.

Data: Ultralytics Carparts-seg (3,833 images, 23 part classes, CC BY 4.0). It was the only open
dataset I found with left and right in the part labels, and I checked that it uses the car's own
left/right. Non-vehicle images come from COCO128.

Since Carparts is a segmentation dataset, I generated classification data from it: each annotated
part becomes a crop with its full label, and images showing most of the car become front/rear/side
views. Wheels and unlabelled doors/lights get their side from the parts around them.

Augmentation: normal horizontal flipping would break the left/right labels, so I turned it off and
instead mirrored every training image myself with Left and Right swapped in the label.

App: Streamlit for the UI and FastAPI for a small REST API (for a Flutter client).

## What I tried

| Version | Approach | Accuracy | Avg time |
|---|---|---|---|
| 1 | Part segmentation + rules, Gemini fallback | 36.1% (36 images) | 4.0 s |
| 2 | Better rules, less Gemini | 58.3% (36 images) | 0.69 s |
| 3 | Classifier on the 26 labels (YOLO11s-cls) + mirrored averaging | 85.7% (112 images) | 0.14 s |
| 4 | Same with YOLO11m-cls, 50 epochs, 320 px, more crops | 87.8% (115 images) | 0.32 s |

The rule-based version kept picking the wrong neighbouring part (door instead of wheel, bumper
instead of hood). Training directly on the task labels fixed most of that.

## Errors

14 wrong out of 115:
- 5 are wheels. 4 of the 5 "Front Right Wheel" images were wrong. A close-up of a wheel shows very
  little of the car, and the wheel training labels were worked out from the parts around them,
  so I think some of those labels are wrong.
- 6 are left/right swaps on lights (mostly taillights). These close-ups often don't show enough of
  the car to tell which side it is.
- 3 others: a front right door predicted as hood, a right side view as front view, and a trunk as
  rear view (the last two are partly a matter of how much of the car is in the crop).

Most of the wrong answers have lower confidence, so in the app many of them show as
"not sure, take another photo" rather than as a confident wrong label.

## Operating cost

The classifier and the part detector run locally, so there's no cost per image. Gemini is only
called for photos the classifier can't place; each call uses about 1,700 input and 55 output tokens,
so the cost is that times the current Gemini Flash price. The free tier was enough for development.
Without an API key (`RECOGNIZER=cls`) the app runs fully offline.

For hosting, the app doesn't keep state, so a small VM or a container (e.g. Cloud Run) is enough
and it can scale out if needed.

## Limitations

- 87.8% is under the 95% target, mostly because of wheels and left/right on light close-ups.
- No training images for interior, dashboard and engine bay, so these need Gemini and internet.
- The test images come from the same dataset as the training data. Real photos from other phones
  or unusual vehicles (trucks, three-wheelers) will probably score lower.
- Confidence is the model's softmax score, not a calibrated probability.
- Photos sent to the Gemini fallback leave the device.
- Licences: Carparts-seg is CC BY 4.0, Ultralytics YOLO is AGPL-3.0.

## Next steps

- Check and fix the derived wheel labels, which look like the main source of errors.
- More wheel and light close-ups, and photos from real phones in different conditions.
- Add interior, dashboard and engine bay photos so all 26 labels work offline.
- Retrain on saved user corrections.
- Live camera recognition (only single photos from the camera for now).
