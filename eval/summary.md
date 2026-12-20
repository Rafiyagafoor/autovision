# Evaluation results

- Recognizer: `cls`
- Images tested: **115**
- Accuracy (exact full-label match, before user corrections): **101/115 = 87.8%**
- Time per image: avg **0.32 s**, median 0.22 s, p95 0.47 s, max 10.39 s
- Images under 2 s: 114/115

## Accuracy by category

| Category | Correct | Total | Accuracy |
|---|---|---|---|
| Exterior | 77 | 90 | 86% |
| Unrelated | 5 | 5 | 100% |
| Whole Vehicle | 19 | 20 | 95% |

## All results

| # | File | Expected | Predicted | Conf. % | Time (s) | Correct |
|---|---|---|---|---|---|---|
| 1 | cls_001.jpg | Front Bumper | Front Bumper | 100.0 | 10.39 | ✅ |
| 2 | cls_002.jpg | Front Bumper | Front Bumper | 99.6 | 0.46 | ✅ |
| 3 | cls_003.jpg | Front Bumper | Front Bumper | 64.2 | 0.48 | ✅ |
| 4 | cls_004.jpg | Front Bumper | Front Bumper | 100.0 | 0.49 | ✅ |
| 5 | cls_005.jpg | Front Bumper | Front Bumper | 100.0 | 0.57 | ✅ |
| 6 | cls_006.jpg | Front Left Door | Front Left Door | 100.0 | 0.6 | ✅ |
| 7 | cls_007.jpg | Front Left Door | Front Left Door | 99.7 | 0.67 | ✅ |
| 8 | cls_008.jpg | Front Left Door | Front Left Door | 94.1 | 0.24 | ✅ |
| 9 | cls_009.jpg | Front Left Door | Front Left Door | 100.0 | 0.23 | ✅ |
| 10 | cls_010.jpg | Front Left Door | Front Left Door | 100.0 | 0.23 | ✅ |
| 11 | cls_011.jpg | Front Left Wheel | Front Left Wheel | 100.0 | 0.25 | ✅ |
| 12 | cls_012.jpg | Front Left Wheel | Front Left Wheel | 83.1 | 0.21 | ✅ |
| 13 | cls_013.jpg | Front Left Wheel | Front Left Wheel | 99.6 | 0.22 | ✅ |
| 14 | cls_014.jpg | Front Left Wheel | Front Left Wheel | 97.2 | 0.22 | ✅ |
| 15 | cls_015.jpg | Front Left Wheel | Front Left Wheel | 100.0 | 0.24 | ✅ |
| 16 | cls_016.jpg | Front Right Door | Front Right Door | 99.9 | 0.21 | ✅ |
| 17 | cls_017.jpg | Front Right Door | Front Right Door | 100.0 | 0.21 | ✅ |
| 18 | cls_018.jpg | Front Right Door | Front Right Door | 100.0 | 0.22 | ✅ |
| 19 | cls_019.jpg | Front Right Door | Hood | 99.9 | 0.22 | ❌ |
| 20 | cls_020.jpg | Front Right Door | Front Right Door | 100.0 | 0.21 | ✅ |
| 21 | cls_021.jpg | Front Right Wheel | Rear Left Wheel | 67.7 | 0.21 | ❌ |
| 22 | cls_022.jpg | Front Right Wheel | Front Right Wheel | 99.6 | 0.24 | ✅ |
| 23 | cls_023.jpg | Front Right Wheel | Rear Left Wheel | 68.2 | 0.23 | ❌ |
| 24 | cls_024.jpg | Front Right Wheel | Front Left Wheel | 95.2 | 0.22 | ❌ |
| 25 | cls_025.jpg | Front Right Wheel | Front Left Wheel | 65.2 | 0.23 | ❌ |
| 26 | cls_026.jpg | Front View | Front View | 100.0 | 0.24 | ✅ |
| 27 | cls_027.jpg | Front View | Front View | 100.0 | 0.22 | ✅ |
| 28 | cls_028.jpg | Front View | Front View | 100.0 | 0.22 | ✅ |
| 29 | cls_029.jpg | Front View | Front View | 100.0 | 0.22 | ✅ |
| 30 | cls_030.jpg | Front View | Front View | 100.0 | 0.23 | ✅ |
| 31 | cls_031.jpg | Hood | Hood | 100.0 | 0.22 | ✅ |
| 32 | cls_032.jpg | Hood | Hood | 100.0 | 0.22 | ✅ |
| 33 | cls_033.jpg | Hood | Hood | 100.0 | 0.23 | ✅ |
| 34 | cls_034.jpg | Hood | Hood | 100.0 | 0.23 | ✅ |
| 35 | cls_035.jpg | Hood | Hood | 99.4 | 0.22 | ✅ |
| 36 | cls_036.jpg | Left Headlight | Left Headlight | 86.0 | 0.22 | ✅ |
| 37 | cls_037.jpg | Left Headlight | Left Headlight | 100.0 | 0.24 | ✅ |
| 38 | cls_038.jpg | Left Headlight | Right Headlight | 99.4 | 0.22 | ❌ |
| 39 | cls_039.jpg | Left Headlight | Left Headlight | 100.0 | 0.2 | ✅ |
| 40 | cls_040.jpg | Left Headlight | Left Headlight | 100.0 | 0.24 | ✅ |
| 41 | cls_041.jpg | Left Side Mirror | Left Side Mirror | 100.0 | 0.22 | ✅ |
| 42 | cls_042.jpg | Left Side Mirror | Left Side Mirror | 100.0 | 0.2 | ✅ |
| 43 | cls_043.jpg | Left Side Mirror | Left Side Mirror | 99.3 | 0.22 | ✅ |
| 44 | cls_044.jpg | Left Side Mirror | Left Side Mirror | 100.0 | 0.22 | ✅ |
| 45 | cls_045.jpg | Left Side Mirror | Left Side Mirror | 99.9 | 0.25 | ✅ |
| 46 | cls_046.jpg | Left Side View | Left Side View | 100.0 | 0.23 | ✅ |
| 47 | cls_047.jpg | Left Side View | Left Side View | 100.0 | 0.21 | ✅ |
| 48 | cls_048.jpg | Left Side View | Left Side View | 100.0 | 0.23 | ✅ |
| 49 | cls_049.jpg | Left Side View | Left Side View | 100.0 | 0.22 | ✅ |
| 50 | cls_050.jpg | Left Side View | Left Side View | 100.0 | 0.25 | ✅ |
| 51 | cls_051.jpg | Left Taillight | Right Headlight | 56.9 | 0.22 | ❌ |
| 52 | cls_052.jpg | Left Taillight | Right Taillight | 96.8 | 0.21 | ❌ |
| 53 | cls_053.jpg | Left Taillight | Right Taillight | 65.3 | 0.22 | ❌ |
| 54 | cls_054.jpg | Left Taillight | Left Taillight | 100.0 | 0.21 | ✅ |
| 55 | cls_055.jpg | Left Taillight | Left Taillight | 100.0 | 0.22 | ✅ |
| 56 | cls_056.jpg | Rear Bumper | Rear Bumper | 90.8 | 0.22 | ✅ |
| 57 | cls_057.jpg | Rear Bumper | Rear Bumper | 100.0 | 0.22 | ✅ |
| 58 | cls_058.jpg | Rear Bumper | Rear Bumper | 100.0 | 0.21 | ✅ |
| 59 | cls_059.jpg | Rear Bumper | Rear Bumper | 100.0 | 0.21 | ✅ |
| 60 | cls_060.jpg | Rear Bumper | Rear Bumper | 69.1 | 0.2 | ✅ |
| 61 | cls_061.jpg | Rear Left Door | Rear Left Door | 100.0 | 0.23 | ✅ |
| 62 | cls_062.jpg | Rear Left Door | Rear Left Door | 100.0 | 0.21 | ✅ |
| 63 | cls_063.jpg | Rear Left Door | Rear Left Door | 99.9 | 0.23 | ✅ |
| 64 | cls_064.jpg | Rear Left Door | Rear Left Door | 100.0 | 0.22 | ✅ |
| 65 | cls_065.jpg | Rear Left Door | Rear Left Door | 100.0 | 0.22 | ✅ |
| 66 | cls_066.jpg | Rear Left Wheel | Rear Left Wheel | 100.0 | 0.2 | ✅ |
| 67 | cls_067.jpg | Rear Left Wheel | Rear Left Wheel | 81.4 | 0.22 | ✅ |
| 68 | cls_068.jpg | Rear Left Wheel | Rear Left Wheel | 86.0 | 0.22 | ✅ |
| 69 | cls_069.jpg | Rear Left Wheel | Rear Left Wheel | 50.9 | 0.2 | ✅ |
| 70 | cls_070.jpg | Rear Left Wheel | Rear Left Wheel | 61.5 | 0.22 | ✅ |
| 71 | cls_071.jpg | Rear Right Door | Rear Right Door | 100.0 | 0.22 | ✅ |
| 72 | cls_072.jpg | Rear Right Door | Rear Right Door | 100.0 | 0.23 | ✅ |
| 73 | cls_073.jpg | Rear Right Door | Rear Right Door | 100.0 | 0.21 | ✅ |
| 74 | cls_074.jpg | Rear Right Door | Rear Right Door | 100.0 | 0.21 | ✅ |
| 75 | cls_075.jpg | Rear Right Door | Rear Right Door | 100.0 | 0.22 | ✅ |
| 76 | cls_076.jpg | Rear Right Wheel | Front Left Wheel | 98.2 | 0.22 | ❌ |
| 77 | cls_077.jpg | Rear Right Wheel | Rear Right Wheel | 100.0 | 0.21 | ✅ |
| 78 | cls_078.jpg | Rear Right Wheel | Rear Right Wheel | 100.0 | 0.23 | ✅ |
| 79 | cls_079.jpg | Rear Right Wheel | Rear Right Wheel | 93.5 | 0.22 | ✅ |
| 80 | cls_080.jpg | Rear Right Wheel | Rear Right Wheel | 75.9 | 0.22 | ✅ |
| 81 | cls_081.jpg | Rear View | Rear View | 100.0 | 0.23 | ✅ |
| 82 | cls_082.jpg | Rear View | Rear View | 99.7 | 0.22 | ✅ |
| 83 | cls_083.jpg | Rear View | Rear View | 100.0 | 0.23 | ✅ |
| 84 | cls_084.jpg | Rear View | Rear View | 98.9 | 0.22 | ✅ |
| 85 | cls_085.jpg | Rear View | Rear View | 100.0 | 0.2 | ✅ |
| 86 | cls_086.jpg | Right Headlight | Right Headlight | 100.0 | 0.21 | ✅ |
| 87 | cls_087.jpg | Right Headlight | Right Headlight | 100.0 | 0.22 | ✅ |
| 88 | cls_088.jpg | Right Headlight | Right Headlight | 100.0 | 0.21 | ✅ |
| 89 | cls_089.jpg | Right Headlight | Right Headlight | 99.9 | 0.21 | ✅ |
| 90 | cls_090.jpg | Right Headlight | Right Headlight | 100.0 | 0.22 | ✅ |
| 91 | cls_091.jpg | Right Side Mirror | Right Side Mirror | 97.3 | 0.22 | ✅ |
| 92 | cls_092.jpg | Right Side Mirror | Right Side Mirror | 99.8 | 0.22 | ✅ |
| 93 | cls_093.jpg | Right Side Mirror | Right Side Mirror | 99.9 | 0.22 | ✅ |
| 94 | cls_094.jpg | Right Side Mirror | Right Side Mirror | 100.0 | 0.22 | ✅ |
| 95 | cls_095.jpg | Right Side Mirror | Right Side Mirror | 100.0 | 0.21 | ✅ |
| 96 | cls_096.jpg | Right Side View | Right Side View | 100.0 | 0.23 | ✅ |
| 97 | cls_097.jpg | Right Side View | Front View | 98.1 | 0.22 | ❌ |
| 98 | cls_098.jpg | Right Side View | Right Side View | 100.0 | 0.21 | ✅ |
| 99 | cls_099.jpg | Right Side View | Right Side View | 100.0 | 0.22 | ✅ |
| 100 | cls_100.jpg | Right Side View | Right Side View | 99.9 | 0.2 | ✅ |
| 101 | cls_101.jpg | Right Taillight | Right Taillight | 100.0 | 0.21 | ✅ |
| 102 | cls_102.jpg | Right Taillight | Right Taillight | 49.4 | 0.22 | ✅ |
| 103 | cls_103.jpg | Right Taillight | Left Taillight | 52.9 | 0.23 | ❌ |
| 104 | cls_104.jpg | Right Taillight | Right Taillight | 100.0 | 0.21 | ✅ |
| 105 | cls_105.jpg | Right Taillight | Left Taillight | 72.8 | 0.2 | ❌ |
| 106 | cls_106.jpg | Trunk / Tailgate | Rear View | 84.4 | 0.23 | ❌ |
| 107 | cls_107.jpg | Trunk / Tailgate | Trunk / Tailgate | 74.4 | 0.21 | ✅ |
| 108 | cls_108.jpg | Trunk / Tailgate | Trunk / Tailgate | 100.0 | 0.21 | ✅ |
| 109 | cls_109.jpg | Trunk / Tailgate | Trunk / Tailgate | 100.0 | 0.22 | ✅ |
| 110 | cls_110.jpg | Trunk / Tailgate | Trunk / Tailgate | 97.4 | 0.21 | ✅ |
| 111 | cls_111.jpg | Unknown / Non-vehicle | Unknown / Non-vehicle | 100.0 | 0.22 | ✅ |
| 112 | cls_112.jpg | Unknown / Non-vehicle | Unknown / Non-vehicle | 100.0 | 0.2 | ✅ |
| 113 | cls_113.jpg | Unknown / Non-vehicle | Unknown / Non-vehicle | 100.0 | 0.22 | ✅ |
| 114 | cls_114.jpg | Unknown / Non-vehicle | Unknown / Non-vehicle | 100.0 | 0.22 | ✅ |
| 115 | cls_115.jpg | Unknown / Non-vehicle | Unknown / Non-vehicle | 100.0 | 0.2 | ✅ |