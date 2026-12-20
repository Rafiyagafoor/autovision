# runs the recognizer on eval/images and compares with eval/ground_truth.csv
# writes eval/results.csv and eval/summary.md
# usage: python eval/run_eval.py [--delay 0]
import argparse
import sys
import time
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from labels import ALL_LABELS, LABEL_TO_CATEGORY, normalize_label  # noqa: E402
from engine import mode, predict  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--images", default=str(ROOT / "eval" / "images"))
    ap.add_argument("--gt", default=str(ROOT / "eval" / "ground_truth.csv"))
    ap.add_argument("--delay", type=float, default=None,
                    help="seconds between images (default: 7 for gemini, 2 for hybrid, 0 for cv)")
    args = ap.parse_args()

    if args.delay is None:
        args.delay = {"gemini": 7.0, "hybrid": 2.0, "cv": 0.0, "cls": 1.0}[mode()]
    print(f"Recognizer: {mode()}   delay between images: {args.delay}s\n")
    gt = pd.read_csv(args.gt)
    bad = [l for l in gt.expected_label if normalize_label(l) != l]
    if bad:
        sys.exit(f"These expected labels are not in labels.py, fix ground_truth.csv: {set(bad)}")

    rows = []
    rows_done = 0
    for i, r in enumerate(gt.itertuples(), 1):
        path = Path(args.images) / r.filename
        row = {"#": i, "file": r.filename, "expected": r.expected_label}
        if not path.exists():
            print(f"--  skipping {r.filename} (not in {args.images})")
            continue
        else:
            try:
                res = predict(path.read_bytes())
                row.update(predicted=res["label"], confidence=res["confidence"],
                           status=res["status"], time_s=res["latency_s"],
                           input_tokens=res["input_tokens"], output_tokens=res["output_tokens"],
                           engine=res.get("engine"),
                           reasoning=res["reasoning"])
            except Exception as e:
                row.update(predicted=f"(error: {e})")
            row["correct"] = row["predicted"] == r.expected_label
        rows.append(row)
        mark = "OK " if row["correct"] else "XX "
        print(f"{mark}{i:>3}/{len(gt)}  {r.filename:<25} expected={r.expected_label:<22} "
              f"predicted={row['predicted']:<22} {row.get('time_s', '')}s")
        rows_done += 1
        if i < len(gt) and args.delay:
            time.sleep(args.delay)

    if not rows:
        sys.exit("No test images found. Put photos in eval/images/ first.")
    df = pd.DataFrame(rows)
    df.to_csv(ROOT / "eval" / "results.csv", index=False)

    n, ok = len(df), int(df.correct.sum())
    t = df["time_s"].dropna() if "time_s" in df else pd.Series(dtype=float)
    df["category"] = df.expected.map(LABEL_TO_CATEGORY)
    per_cat = df.groupby("category").correct.agg(["sum", "count"])

    lines = [
        "# Evaluation results", "",
        f"- Recognizer: `{mode()}`",
        f"- Images tested: **{n}**",
        f"- Accuracy (exact full-label match, before user corrections): "
        f"**{ok}/{n} = {ok / n * 100:.1f}%**",
    ]
    if len(t):
        lines += [f"- Time per image: avg **{t.mean():.2f} s**, median {t.median():.2f} s, "
                  f"p95 {t.quantile(.95):.2f} s, max {t.max():.2f} s",
                  f"- Images under 2 s: {(t < 2).sum()}/{len(t)}"]
    if "input_tokens" in df and df.input_tokens.notna().any():
        lines.append(f"- Avg tokens per image: {df.input_tokens.mean():.0f} input, "
                     f"{df.output_tokens.mean():.0f} output")
    lines += ["", "## Accuracy by category", "", "| Category | Correct | Total | Accuracy |",
              "|---|---|---|---|"]
    for cat, r in per_cat.iterrows():
        lines.append(f"| {cat} | {int(r['sum'])} | {int(r['count'])} | {r['sum'] / r['count'] * 100:.0f}% |")
    lines += ["", "## All results", "", "| # | File | Expected | Predicted | Conf. % | Time (s) | Correct |",
              "|---|---|---|---|---|---|---|"]
    for r in df.itertuples():
        lines.append(f"| {r[1]} | {r.file} | {r.expected} | {r.predicted} | "
                     f"{getattr(r, 'confidence', '')} | {getattr(r, 'time_s', '')} | "
                     f"{'✅' if r.correct else '❌'} |")
    (ROOT / "eval" / "summary.md").write_text("\n".join(lines), encoding="utf-8")

    print("\n" + "\n".join(lines[:9]))
    print(f"\nSaved eval/results.csv and eval/summary.md")


if __name__ == "__main__":
    main()
