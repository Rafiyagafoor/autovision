# Evaluation results

- Recognizer: `cls`
- Images tested: **112**
- Accuracy (exact full-label match, before user corrections): **96/112 = 85.7%**
- Time per image: avg **0.14 s**, median 0.10 s, p95 0.15 s, max 6.24 s
- Images under 2 s: 111/112

## Accuracy by category

| Category | Correct | Total | Accuracy |
|---|---|---|---|
| Exterior | 72 | 87 | 83% |
| Unrelated | 5 | 5 | 100% |
| Whole Vehicle | 19 | 20 | 95% |

## All results

| # | File | Expected | Predicted | Conf. % | Time (s) | Correct |
|---|---|---|---|---|---|---|
| 1 | cls_001.jpg | Front Bumper | Front Bumper | 100.0 | 6.24 | ✅ |
| 2 | cls_002.jpg | Front Bumper | Front Bumper | 99.9 | 0.04 | ✅ |
| 3 | cls_003.jpg | Front Bumper | Front View | 66.6 | 0.04 | ❌ |
| 4 | cls_004.jpg | Front Bumper | Front Bumper | 71.9 | 0.05 | ✅ |
| 5 | cls_005.jpg | Front Bumper | Front Bumper | 99.8 | 0.05 | ✅ |
| 6 | cls_006.jpg | Front Left Door | Front Left Door | 99.9 | 0.05 | ✅ |
| 7 | cls_007.jpg | Front Left Door | Front Left Door | 100.0 | 0.06 | ✅ |
| 8 | cls_008.jpg | Front Left Door | Front Left Door | 100.0 | 0.06 | ✅ |
| 9 | cls_009.jpg | Front Left Door | Front Left Door | 100.0 | 0.07 | ✅ |
| 10 | cls_010.jpg | Front Left Door | Front Left Door | 100.0 | 0.11 | ✅ |
| 11 | cls_011.jpg | Front Left Wheel | Front Left Wheel | 100.0 | 0.1 | ✅ |
| 12 | cls_012.jpg | Front Left Wheel | Front Left Wheel | 69.0 | 0.12 | ✅ |
| 13 | cls_013.jpg | Front Left Wheel | Front Left Wheel | 98.0 | 0.11 | ✅ |
| 14 | cls_014.jpg | Front Left Wheel | Front Left Wheel | 100.0 | 0.11 | ✅ |
| 15 | cls_015.jpg | Front Left Wheel | Front Left Wheel | 100.0 | 0.12 | ✅ |
| 16 | cls_016.jpg | Front Right Door | Front Right Door | 100.0 | 0.09 | ✅ |
| 17 | cls_017.jpg | Front Right Door | Front Right Door | 100.0 | 0.1 | ✅ |
| 18 | cls_018.jpg | Front Right Door | Front Right Door | 100.0 | 0.14 | ✅ |
| 19 | cls_019.jpg | Front Right Door | Front Right Door | 100.0 | 0.09 | ✅ |
| 20 | cls_020.jpg | Front Right Door | Front Left Door | 99.9 | 0.1 | ❌ |
| 21 | cls_021.jpg | Front Right Wheel | Rear Left Wheel | 58.7 | 0.09 | ❌ |
| 22 | cls_022.jpg | Front Right Wheel | Front Right Wheel | 87.8 | 0.1 | ✅ |
| 23 | cls_023.jpg | Front Right Wheel | Front Left Wheel | 57.1 | 0.13 | ❌ |
| 24 | cls_024.jpg | Front Right Wheel | Front Left Wheel | 94.0 | 0.11 | ❌ |
| 25 | cls_025.jpg | Front Right Wheel | Rear Left Wheel | 74.8 | 0.07 | ❌ |
| 26 | cls_026.jpg | Front View | Front View | 100.0 | 0.12 | ✅ |
| 27 | cls_027.jpg | Front View | Front View | 99.9 | 0.1 | ✅ |
| 28 | cls_028.jpg | Front View | Front View | 100.0 | 0.1 | ✅ |
| 29 | cls_029.jpg | Front View | Front View | 100.0 | 0.1 | ✅ |
| 30 | cls_030.jpg | Front View | Front Bumper | 61.4 | 0.1 | ❌ |
| 31 | cls_031.jpg | Hood | Hood | 100.0 | 0.09 | ✅ |
| 32 | cls_032.jpg | Hood | Hood | 100.0 | 0.11 | ✅ |
| 33 | cls_033.jpg | Hood | Hood | 100.0 | 0.11 | ✅ |
| 34 | cls_034.jpg | Hood | Hood | 83.1 | 0.09 | ✅ |
| 35 | cls_035.jpg | Hood | Hood | 100.0 | 0.09 | ✅ |
| 36 | cls_036.jpg | Left Headlight | Left Headlight | 88.7 | 0.09 | ✅ |
| 37 | cls_037.jpg | Left Headlight | Left Headlight | 100.0 | 0.1 | ✅ |
| 38 | cls_038.jpg | Left Headlight | Left Headlight | 100.0 | 0.09 | ✅ |
| 39 | cls_039.jpg | Left Headlight | Left Headlight | 99.7 | 0.09 | ✅ |
| 40 | cls_040.jpg | Left Headlight | Left Headlight | 100.0 | 0.1 | ✅ |
| 41 | cls_041.jpg | Left Side Mirror | Left Side Mirror | 99.9 | 0.11 | ✅ |
| 42 | cls_042.jpg | Left Side Mirror | Left Side Mirror | 99.6 | 0.09 | ✅ |
| 43 | cls_043.jpg | Left Side Mirror | Front Left Wheel | 36.8 | 0.09 | ❌ |
| 44 | cls_044.jpg | Left Side View | Left Side View | 100.0 | 0.05 | ✅ |
| 45 | cls_045.jpg | Left Side View | Left Side View | 100.0 | 0.13 | ✅ |
| 46 | cls_046.jpg | Left Side View | Left Side View | 100.0 | 0.11 | ✅ |
| 47 | cls_047.jpg | Left Side View | Left Side View | 100.0 | 0.09 | ✅ |
| 48 | cls_048.jpg | Left Side View | Left Side View | 91.2 | 0.12 | ✅ |
| 49 | cls_049.jpg | Left Taillight | Right Taillight | 96.4 | 0.14 | ❌ |
| 50 | cls_050.jpg | Left Taillight | Left Taillight | 100.0 | 0.15 | ✅ |
| 51 | cls_051.jpg | Left Taillight | Left Taillight | 100.0 | 0.13 | ✅ |
| 52 | cls_052.jpg | Left Taillight | Left Taillight | 55.9 | 0.14 | ✅ |
| 53 | cls_053.jpg | Left Taillight | Left Taillight | 99.9 | 0.11 | ✅ |
| 54 | cls_054.jpg | Rear Bumper | Front Bumper | 51.7 | 0.15 | ❌ |
| 55 | cls_055.jpg | Rear Bumper | Rear Bumper | 100.0 | 0.14 | ✅ |
| 56 | cls_056.jpg | Rear Bumper | Rear Bumper | 59.4 | 0.15 | ✅ |
| 57 | cls_057.jpg | Rear Bumper | Rear Bumper | 99.4 | 0.14 | ✅ |
| 58 | cls_058.jpg | Rear Bumper | Rear Bumper | 100.0 | 0.14 | ✅ |
| 59 | cls_059.jpg | Rear Left Door | Rear Left Door | 100.0 | 0.1 | ✅ |
| 60 | cls_060.jpg | Rear Left Door | Rear Left Door | 99.8 | 0.12 | ✅ |
| 61 | cls_061.jpg | Rear Left Door | Rear Left Door | 100.0 | 0.11 | ✅ |
| 62 | cls_062.jpg | Rear Left Door | Front Left Door | 84.1 | 0.1 | ❌ |
| 63 | cls_063.jpg | Rear Left Door | Rear Left Door | 100.0 | 0.15 | ✅ |
| 64 | cls_064.jpg | Rear Left Wheel | Rear Left Wheel | 100.0 | 0.11 | ✅ |
| 65 | cls_065.jpg | Rear Left Wheel | Front Right Wheel | 75.0 | 0.11 | ❌ |
| 66 | cls_066.jpg | Rear Left Wheel | Rear Left Wheel | 96.3 | 0.1 | ✅ |
| 67 | cls_067.jpg | Rear Left Wheel | Rear Left Wheel | 99.9 | 0.11 | ✅ |
| 68 | cls_068.jpg | Rear Left Wheel | Rear Left Wheel | 99.3 | 0.11 | ✅ |
| 69 | cls_069.jpg | Rear Right Door | Rear Right Door | 100.0 | 0.12 | ✅ |
| 70 | cls_070.jpg | Rear Right Door | Rear Right Door | 100.0 | 0.15 | ✅ |
| 71 | cls_071.jpg | Rear Right Door | Rear Right Door | 100.0 | 0.11 | ✅ |
| 72 | cls_072.jpg | Rear Right Door | Rear Right Door | 100.0 | 0.1 | ✅ |
| 73 | cls_073.jpg | Rear Right Door | Rear Right Door | 100.0 | 0.13 | ✅ |
| 74 | cls_074.jpg | Rear Right Wheel | Front Left Wheel | 64.6 | 0.1 | ❌ |
| 75 | cls_075.jpg | Rear Right Wheel | Front Left Wheel | 44.7 | 0.11 | ❌ |
| 76 | cls_076.jpg | Rear Right Wheel | Rear Right Wheel | 99.5 | 0.11 | ✅ |
| 77 | cls_077.jpg | Rear Right Wheel | Rear Right Wheel | 97.7 | 0.1 | ✅ |
| 78 | cls_078.jpg | Rear Right Wheel | Rear Right Wheel | 99.9 | 0.12 | ✅ |
| 79 | cls_079.jpg | Rear View | Rear View | 100.0 | 0.15 | ✅ |
| 80 | cls_080.jpg | Rear View | Rear View | 98.1 | 0.05 | ✅ |
| 81 | cls_081.jpg | Rear View | Rear View | 84.9 | 0.05 | ✅ |
| 82 | cls_082.jpg | Rear View | Rear View | 97.4 | 0.05 | ✅ |
| 83 | cls_083.jpg | Rear View | Rear View | 99.9 | 0.05 | ✅ |
| 84 | cls_084.jpg | Right Headlight | Right Headlight | 100.0 | 0.05 | ✅ |
| 85 | cls_085.jpg | Right Headlight | Right Headlight | 99.9 | 0.04 | ✅ |
| 86 | cls_086.jpg | Right Headlight | Left Headlight | 98.3 | 0.04 | ❌ |
| 87 | cls_087.jpg | Right Headlight | Right Headlight | 100.0 | 0.05 | ✅ |
| 88 | cls_088.jpg | Right Headlight | Right Headlight | 100.0 | 0.04 | ✅ |
| 89 | cls_089.jpg | Right Side Mirror | Right Side Mirror | 100.0 | 0.05 | ✅ |
| 90 | cls_090.jpg | Right Side Mirror | Right Side Mirror | 99.6 | 0.04 | ✅ |
| 91 | cls_091.jpg | Right Side Mirror | Right Side Mirror | 72.4 | 0.05 | ✅ |
| 92 | cls_092.jpg | Right Side Mirror | Right Side Mirror | 99.8 | 0.04 | ✅ |
| 93 | cls_093.jpg | Right Side View | Right Side View | 100.0 | 0.05 | ✅ |
| 94 | cls_094.jpg | Right Side View | Right Side View | 100.0 | 0.05 | ✅ |
| 95 | cls_095.jpg | Right Side View | Right Side View | 92.2 | 0.05 | ✅ |
| 96 | cls_096.jpg | Right Side View | Right Side View | 100.0 | 0.04 | ✅ |
| 97 | cls_097.jpg | Right Side View | Right Side View | 100.0 | 0.05 | ✅ |
| 98 | cls_098.jpg | Right Taillight | Right Taillight | 80.7 | 0.05 | ✅ |
| 99 | cls_099.jpg | Right Taillight | Right Taillight | 100.0 | 0.05 | ✅ |
| 100 | cls_100.jpg | Right Taillight | Right Taillight | 100.0 | 0.04 | ✅ |
| 101 | cls_101.jpg | Right Taillight | Right Taillight | 99.8 | 0.04 | ✅ |
| 102 | cls_102.jpg | Right Taillight | Right Taillight | 70.4 | 0.04 | ✅ |
| 103 | cls_103.jpg | Trunk / Tailgate | Rear Bumper | 56.4 | 0.05 | ❌ |
| 104 | cls_104.jpg | Trunk / Tailgate | Trunk / Tailgate | 100.0 | 0.05 | ✅ |
| 105 | cls_105.jpg | Trunk / Tailgate | Trunk / Tailgate | 88.2 | 0.05 | ✅ |
| 106 | cls_106.jpg | Trunk / Tailgate | Trunk / Tailgate | 97.5 | 0.04 | ✅ |
| 107 | cls_107.jpg | Trunk / Tailgate | Trunk / Tailgate | 31.8 | 0.05 | ✅ |
| 108 | cls_108.jpg | Unknown / Non-vehicle | Unknown / Non-vehicle | 100.0 | 0.04 | ✅ |
| 109 | cls_109.jpg | Unknown / Non-vehicle | Unknown / Non-vehicle | 100.0 | 0.04 | ✅ |
| 110 | cls_110.jpg | Unknown / Non-vehicle | Unknown / Non-vehicle | 100.0 | 0.12 | ✅ |
| 111 | cls_111.jpg | Unknown / Non-vehicle | Unknown / Non-vehicle | 55.3 | 0.14 | ✅ |
| 112 | cls_112.jpg | Unknown / Non-vehicle | Unknown / Non-vehicle | 100.0 | 0.16 | ✅ |