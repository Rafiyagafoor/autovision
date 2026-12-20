# Evaluation results

- Recognizer: `hybrid`
- Images tested: **36**
- Accuracy (exact full-label match, before user corrections): **21/36 = 58.3%**
- Time per image: avg **0.69 s**, median 0.56 s, p95 0.95 s, max 5.58 s
- Images under 2 s: 35/36

## Accuracy by category

| Category | Correct | Total | Accuracy |
|---|---|---|---|
| Exterior | 21 | 36 | 58% |

## All results

| # | File | Expected | Predicted | Conf. % | Time (s) | Correct |
|---|---|---|---|---|---|---|
| 1 | auto_001.jpg | Front Bumper | Front Bumper | 95.0 | 5.58 | ✅ |
| 2 | auto_002.jpg | Front Bumper | Front Bumper | 95.8 | 1.51 | ✅ |
| 3 | auto_003.jpg | Front Bumper | Right Headlight | 83.9 | 0.57 | ❌ |
| 4 | auto_004.jpg | Front Left Door | Front Left Door | 72.2 | 0.5 | ✅ |
| 5 | auto_005.jpg | Front Left Door | Front Left Door | 83.2 | 0.39 | ✅ |
| 6 | auto_006.jpg | Front Left Door | Rear Left Door | 52.9 | 0.31 | ❌ |
| 7 | auto_007.jpg | Front Right Door | Front Right Door | 84.2 | 0.61 | ✅ |
| 8 | auto_008.jpg | Front Right Door | Front Right Door | 44.4 | 0.54 | ✅ |
| 9 | auto_009.jpg | Front Right Door | Front Right Door | 86.1 | 0.66 | ✅ |
| 10 | auto_010.jpg | Hood | Hood | 94.2 | 0.41 | ✅ |
| 11 | auto_011.jpg | Hood | Hood | 85.7 | 0.42 | ✅ |
| 12 | auto_012.jpg | Hood | Hood | 91.3 | 0.59 | ✅ |
| 13 | auto_013.jpg | Left Headlight | Front Bumper | 59.7 | 0.61 | ❌ |
| 14 | auto_014.jpg | Left Headlight | Trunk / Tailgate | 45.3 | 0.48 | ❌ |
| 15 | auto_015.jpg | Left Headlight | Left Headlight | 44.0 | 0.56 | ✅ |
| 16 | auto_016.jpg | Left Taillight | Right Taillight | 80.7 | 0.55 | ❌ |
| 17 | auto_017.jpg | Left Taillight | Trunk / Tailgate | 69.9 | 0.63 | ❌ |
| 18 | auto_018.jpg | Left Taillight | Front Bumper | 53.2 | 0.48 | ❌ |
| 19 | auto_019.jpg | Rear Bumper | Rear Right Wheel | 80.7 | 0.39 | ❌ |
| 20 | auto_020.jpg | Rear Bumper | Rear Bumper | 82.9 | 0.76 | ✅ |
| 21 | auto_021.jpg | Rear Bumper | Rear Bumper | 93.7 | 0.65 | ✅ |
| 22 | auto_022.jpg | Rear Left Door | Front Right Door | 65.6 | 0.42 | ❌ |
| 23 | auto_023.jpg | Rear Left Door | Rear Right Door | 39.4 | 0.52 | ❌ |
| 24 | auto_024.jpg | Rear Left Door | Rear Left Door | 96.9 | 0.63 | ✅ |
| 25 | auto_025.jpg | Rear Right Door | Front Right Door | 77.1 | 0.31 | ❌ |
| 26 | auto_026.jpg | Rear Right Door | Rear Right Door | 93.0 | 0.61 | ✅ |
| 27 | auto_027.jpg | Rear Right Door | Rear Right Door | 91.2 | 0.57 | ✅ |
| 28 | auto_028.jpg | Right Headlight | Right Headlight | 77.3 | 0.21 | ✅ |
| 29 | auto_029.jpg | Right Headlight | Right Headlight | 58.2 | 0.28 | ✅ |
| 30 | auto_030.jpg | Right Headlight | Hood | 88.9 | 0.49 | ❌ |
| 31 | auto_031.jpg | Right Taillight | Rear Bumper | 35.1 | 0.74 | ❌ |
| 32 | auto_032.jpg | Right Taillight | Trunk / Tailgate | 56.4 | 0.68 | ❌ |
| 33 | auto_033.jpg | Right Taillight | Trunk / Tailgate | 43.1 | 0.35 | ❌ |
| 34 | auto_034.jpg | Trunk / Tailgate | Trunk / Tailgate | 90.8 | 0.68 | ✅ |
| 35 | auto_035.jpg | Trunk / Tailgate | Trunk / Tailgate | 86.3 | 0.54 | ✅ |
| 36 | auto_036.jpg | Trunk / Tailgate | Trunk / Tailgate | 56.1 | 0.71 | ✅ |