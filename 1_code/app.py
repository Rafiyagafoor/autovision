# streamlit app - run with: streamlit run app.py
import csv
import datetime
import io
import hashlib
import html
import json
import os
from pathlib import Path

import streamlit as st

from engine import mode, predict
from labels import ALL_LABELS, CATEGORIES, display_category
from quality import check_quality
from recognizer import prepare_image

DATA_DIR = Path("data")
CORRECTIONS_FILE = DATA_DIR / "corrections.jsonl"
CORRECTED_IMAGES = DATA_DIR / "corrected_images"

st.set_page_config(page_title="AutoVision AI", layout="wide", initial_sidebar_state="collapsed")

# styles
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
html, body, [class*="css"], .stMarkdown, .stButton button {font-family: 'Inter', sans-serif;}
#MainMenu, footer, header [data-testid="stToolbar"] {visibility: hidden;}
.stApp {background:
    radial-gradient(900px 500px at 12% -10%, rgba(79,70,229,.28), transparent 60%),
    radial-gradient(800px 500px at 95% 10%, rgba(14,165,233,.18), transparent 60%),
    #05060a;}
.block-container {padding: 2.2rem 3rem 2rem 3rem; max-width: 100% !important;}

/* hero */
.hero {position: relative; padding: 34px 0 10px 0; text-align: center;}
.pill {display:inline-flex; gap:8px; align-items:center; padding:6px 14px; border-radius:999px;
       border:1px solid rgba(255,255,255,.12); background:rgba(255,255,255,.04);
       color:#a5b4fc; font-size:.78rem; font-weight:600; letter-spacing:.4px;}
.pill .dot {width:7px; height:7px; border-radius:50%; background:#22c55e; box-shadow:0 0 10px #22c55e;}
.h1 {font-size: clamp(2.6rem, 6vw, 4.6rem); font-weight: 800; letter-spacing: -2.5px; line-height: 1.02;
     margin: 18px 0 12px 0; color: #f8fafc;}
.h1 .grad {background: linear-gradient(90deg, #818cf8, #38bdf8 50%, #c084fc);
           -webkit-background-clip: text; background-clip: text; color: transparent;}
.lead {color:#94a3b8; font-size:1.12rem; max-width:680px; margin:0 auto !important; text-align:center;}
.stats {display:flex; justify-content:center; gap:34px; margin-top:22px; flex-wrap:wrap;}
.stat b {display:block; color:#f1f5f9; font-size:1.35rem; font-weight:700;}
.stat span {color:#64748b; font-size:.8rem; letter-spacing:.5px; text-transform:uppercase;}

/* animated car line drawing */
.carwrap {position:relative; max-width:720px; margin:26px auto 6px auto; animation: float 6s ease-in-out infinite;}
.carwrap svg {width:100%; height:auto; filter: drop-shadow(0 0 18px rgba(99,102,241,.45));}
.draw {stroke-dasharray: 1600; stroke-dashoffset: 1600; animation: draw 3.2s ease forwards;}
.scan {position:absolute; top:0; bottom:8%; width:3px; left:0; border-radius:2px;
       background: linear-gradient(180deg, transparent, #38bdf8, transparent);
       box-shadow: 0 0 18px 4px rgba(56,189,248,.55); animation: scan 3.8s ease-in-out infinite 1.2s; opacity:0;}
.ground {height:1px; margin:0 auto; max-width:900px;
         background: linear-gradient(90deg, transparent, rgba(148,163,184,.35), transparent);}
@keyframes draw {to {stroke-dashoffset: 0;}}
@keyframes float {0%,100% {transform: translateY(0)} 50% {transform: translateY(-6px)}}
@keyframes scan {0% {left:4%; opacity:0} 10% {opacity:1} 90% {opacity:1} 100% {left:96%; opacity:0}}

/* glass panels */
.glass {border:1px solid rgba(255,255,255,.08); background: rgba(255,255,255,.035);
        border-radius: 20px; padding: 22px 24px; backdrop-filter: blur(10px);}
.section-t {color:#e2e8f0; font-weight:700; font-size:1.05rem; margin: 6px 0 12px 0;}
.muted {color:#64748b; font-size:.9rem;}

/* result */
.res {border-radius: 22px; padding: 26px 28px; position:relative; overflow:hidden;
      border:1px solid rgba(255,255,255,.1); background: linear-gradient(160deg, rgba(30,41,59,.75), rgba(15,23,42,.75));}
.res:before {content:""; position:absolute; inset:-1px; border-radius:22px; padding:1px;
     background: linear-gradient(135deg, var(--glow), transparent 55%);
     -webkit-mask: linear-gradient(#000 0 0) content-box, linear-gradient(#000 0 0);
     -webkit-mask-composite: xor; mask-composite: exclude; pointer-events:none;}
.res .cat {color:#94a3b8; font-size:.78rem; font-weight:700; letter-spacing:1.6px; text-transform:uppercase;}
.res .lbl {color:#f8fafc; font-size:2.3rem; font-weight:800; letter-spacing:-1px; margin:6px 0 12px 0; line-height:1.1;}
.res .meta {display:flex; align-items:center; gap:12px; color:#cbd5e1; font-size:1.05rem; flex-wrap:wrap;}
.badge {padding:4px 12px; border-radius:999px; font-size:.8rem; font-weight:700;}
.b-ok {background:rgba(34,197,94,.14); color:#4ade80; border:1px solid rgba(34,197,94,.35);}
.b-warn {background:rgba(245,158,11,.14); color:#fbbf24; border:1px solid rgba(245,158,11,.35);}
.bar {height:8px; border-radius:999px; background:rgba(255,255,255,.08); margin:18px 0 12px 0; overflow:hidden;}
.bar > div {height:100%; border-radius:999px; box-shadow:0 0 14px var(--glow);}
.foot {color:#64748b; font-size:.85rem;}
.why {color:#64748b; font-size:.85rem; margin-top:8px;}

.steps {display:grid; grid-template-columns:repeat(3,1fr); gap:12px;}
.step {border:1px solid rgba(255,255,255,.08); border-radius:16px; padding:16px; background:rgba(255,255,255,.025);}
.step .n {color:#818cf8; font-weight:800; font-size:.8rem; letter-spacing:1px;}
.step b {display:block; color:#e2e8f0; margin-top:6px;} .step p {color:#64748b; font-size:.85rem; margin:4px 0 0 0;}
.chip {display:inline-block; padding:5px 11px; margin:3px; border-radius:999px; font-size:.78rem; color:#cbd5e1;
       border:1px solid rgba(255,255,255,.1); background:rgba(255,255,255,.03);}
.grp {color:#94a3b8; font-size:.75rem; font-weight:700; letter-spacing:1.4px; text-transform:uppercase; margin:12px 0 4px 0;}

/* streamlit widgets on dark */
[data-testid="stFileUploaderDropzone"] {background: rgba(255,255,255,.03); border:1px dashed rgba(129,140,248,.45); border-radius:16px;}
.stTabs [data-baseweb="tab-list"] {gap: 6px;}
.stTabs [data-baseweb="tab"] {background: rgba(255,255,255,.04); border-radius: 10px; padding: 8px 16px;}
.stButton button {border-radius: 12px; font-weight: 600;}
[data-testid="stImage"] img {border-radius: 18px; border:1px solid rgba(255,255,255,.08);}
.prow {display:flex; align-items:center; gap:10px; padding:8px 0; border-bottom:1px solid rgba(255,255,255,.06);}
.sw {width:12px; height:12px; border-radius:4px; flex:none;}
.pl {color:#e2e8f0; flex:1;} .pc {color:#94a3b8; font-variant-numeric: tabular-nums;}
.footer {text-align:center; color:#475569; font-size:.8rem; margin:46px 0 10px 0;}
</style>
""", unsafe_allow_html=True)

history = st.session_state.setdefault("history", [])
cache = st.session_state.setdefault("results", {})

# header
CAR_SVG = """
<svg viewBox="0 0 640 210" xmlns="http://www.w3.org/2000/svg" fill="none">
  <defs><linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="#818cf8"/>
  <stop offset=".5" stop-color="#38bdf8"/><stop offset="1" stop-color="#c084fc"/></linearGradient></defs>
  <g stroke="url(#g)" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">
    <path class="draw" d="M36 150 L44 124 Q52 110 78 106 L150 98 L214 58 Q232 46 262 44 L378 44
      Q412 44 440 62 L496 98 Q566 104 592 118 Q604 126 604 150 L560 150 M484 150 L208 150 M132 150 L36 150"/>
    <path class="draw" d="M226 94 L262 58 Q272 52 290 52 L332 52 L332 94 Z"/>
    <path class="draw" d="M346 52 L380 52 Q404 52 424 66 L462 94 L346 94 Z"/>
    <path class="draw" d="M332 100 L332 146 M214 104 L470 104"/>
    <circle class="draw" cx="170" cy="150" r="34"/><circle class="draw" cx="170" cy="150" r="14"/>
    <circle class="draw" cx="522" cy="150" r="34"/><circle class="draw" cx="522" cy="150" r="14"/>
    <path class="draw" d="M586 124 L600 126 M44 128 L58 126"/>
  </g>
</svg>"""

n = len(history)
avg_t = f"{sum(h['t'] for h in history) / n:.2f}s" if n else "&lt;1s"
st.markdown(f"""
<div class="hero">
  <span class="pill"><span class="dot"></span>Computer vision · Vehicle inspection</span>
  <div class="h1">See every part.<br><span class="grad">Instantly.</span></div>
  <p class="lead">AutoVision identifies the vehicle part or view in any photo, from doors and headlights
  to the engine bay, using the vehicle's own left and right.</p>
  <div class="carwrap">{CAR_SVG}<div class="scan"></div></div>
  <div class="ground"></div>
  <div class="stats">
    <div class="stat"><b>26</b><span>Labels</span></div>
    <div class="stat"><b>{avg_t}</b><span>Per image</span></div>
    <div class="stat"><b>{n}</b><span>This session</span></div>
  </div>
</div>
""", unsafe_allow_html=True)

st.write("")

# input
left, right = st.columns([1.05, 1], gap="large")

with left:
    st.markdown("<div class='section-t'>Add a photo</div>", unsafe_allow_html=True)
    tab_upload, tab_camera, tab_batch = st.tabs(["Upload", "Camera", "Batch"])
    with tab_upload:
        uploaded = st.file_uploader("Drop a JPG, PNG or WEBP image", type=["jpg", "jpeg", "png", "webp"],
                                    label_visibility="collapsed")
    with tab_camera:
        captured = st.camera_input("Point the camera at the vehicle", label_visibility="collapsed")
    with tab_batch:
        batch = st.file_uploader("Select several images", type=["jpg", "jpeg", "png", "webp"],
                                 accept_multiple_files=True, label_visibility="collapsed")
        if batch:
            if st.button(f"Analyse {len(batch)} images", type="primary", width="stretch"):
                rows, progress = [], st.progress(0.0)
                for k, f in enumerate(batch):
                    try:
                        r = predict(f.getvalue())
                        rows.append({"File": f.name, "Prediction": f"{r['category']} / {r['label']}",
                                     "Confidence %": r["confidence"], "Status": r["status"],
                                     "Time (s)": r["latency_s"]})
                        history.append({"label": r["label"], "conf": r["confidence"], "t": r["latency_s"]})
                    except Exception as e:
                        rows.append({"File": f.name, "Prediction": f"Error: {e}", "Confidence %": None,
                                     "Status": "Error", "Time (s)": None})
                    progress.progress((k + 1) / len(batch))
                st.session_state["batch_rows"] = rows
            rows = st.session_state.get("batch_rows")
            if rows:
                st.dataframe(rows, hide_index=True, width="stretch")
                buf = io.StringIO()
                writer = csv.DictWriter(buf, fieldnames=list(rows[0].keys()))
                writer.writeheader(); writer.writerows(rows)
                st.download_button("Download results (CSV)", buf.getvalue(), "autovision_results.csv",
                                   "text/csv", width="stretch")
    source = captured or uploaded


def footer():
    st.markdown(f"<div class='footer'>AutoVision AI · engine: {html.escape(mode())} · "
                "left/right = the vehicle's own, seen from the driver's seat</div>", unsafe_allow_html=True)


if source is None:
    with right:
        st.markdown("<div class='section-t'>How it works</div>", unsafe_allow_html=True)
        st.markdown("""
<div class="steps">
  <div class="step"><span class="n">01</span><b>Capture</b><p>Upload a photo or use the camera.</p></div>
  <div class="step"><span class="n">02</span><b>Recognise</b><p>Part or view with a confidence score.</p></div>
  <div class="step"><span class="n">03</span><b>Review</b><p>Confirm or correct in one click.</p></div>
</div>""", unsafe_allow_html=True)
        chips = "".join(
            f"<div class='grp'>{html.escape(display_category(labels[0]))}</div>" +
            "".join(f"<span class='chip'>{html.escape(l)}</span>" for l in labels)
            for labels in CATEGORIES.values())
        st.markdown(f"<div class='section-t' style='margin-top:22px'>What it recognises</div>{chips}",
                    unsafe_allow_html=True)
    footer()
    st.stop()

image_bytes = source.getvalue()
image_id = hashlib.sha256(image_bytes).hexdigest()[:16]

try:
    _, original = prepare_image(image_bytes)
except ValueError as e:
    with right:
        st.error(str(e))
    st.stop()

with left:
    st.image(original)
    for warning in check_quality(original):
        st.warning(warning)

if image_id not in cache:
    with right:
        with st.spinner("Analysing…"):
            try:
                r = predict(image_bytes)
            except ValueError as e:
                st.error(str(e))
                st.stop()
            except RuntimeError as e:
                st.error(f"{e} Please try again in a few seconds.")
                st.stop()
            except Exception as e:
                st.error(f"Something went wrong while contacting the recognition service: {e}")
                st.stop()
            cache[image_id] = r
            history.append({"label": r["label"], "conf": r["confidence"], "t": r["latency_s"]})
result = cache[image_id]

# result
conf = float(result["confidence"])
ok = result["status"] == "Detected"
glow = "#22c55e" if conf >= 85 else "#f59e0b" if conf >= 70 else "#ef4444"
why = f"<div class='why'>{html.escape(str(result['reasoning']))}</div>" if result.get("reasoning") else ""
with right:
    st.markdown("<div class='section-t'>Prediction</div>", unsafe_allow_html=True)
    st.markdown(f"""
<div class="res" style="--glow:{glow}">
  <div class="cat">{html.escape(result['category'])}</div>
  <div class="lbl">{html.escape(result['label'])}</div>
  <div class="meta"><span><b>{conf}%</b> confidence</span> /
    <span class="badge {'b-ok' if ok else 'b-warn'}">{'Detected' if ok else 'Unclear'}</span></div>
  <div class="bar"><div style="width:{min(conf, 100)}%; background:{glow};"></div></div>
  <div class="foot">{result['latency_s']} s · {html.escape(str(result.get('engine', mode())))}</div>
  {why}
</div>""", unsafe_allow_html=True)

    if not ok:
        st.warning("Not sure about this one. Please take another photo that shows more of the vehicle, "
                   "for example with a headlight, bumper or mirror in view so the side is clear.")

    def save_feedback(corrected: str, confirmed: bool):
        DATA_DIR.mkdir(exist_ok=True)
        CORRECTED_IMAGES.mkdir(exist_ok=True)
        (CORRECTED_IMAGES / f"{image_id}.jpg").write_bytes(image_bytes)
        record = {
            "timestamp": datetime.datetime.now().isoformat(timespec="seconds"),
            "image_id": image_id, "predicted": result["label"], "confidence": result["confidence"],
            "corrected": corrected, "confirmed_correct": confirmed, "model": result.get("model"),
        }
        with CORRECTIONS_FILE.open("a", encoding="utf-8") as f:
            f.write(json.dumps(record) + "\n")

    st.write("")
    b1, b2 = st.columns([1, 1.6])
    if b1.button("Correct", type="primary", width="stretch"):
        save_feedback(result["label"], confirmed=True)
        st.toast("Confirmation saved.")
    with b2.expander("Wrong? Fix the label"):
        idx = ALL_LABELS.index(result["label"]) if result["label"] in ALL_LABELS else 0
        new_label = st.selectbox("Correct label", ALL_LABELS, index=idx)
        if st.button("Save correction", width="stretch"):
            save_feedback(new_label, confirmed=(new_label == result["label"]))
            result["label"], result["category"] = new_label, display_category(new_label)
            st.toast(f"Saved: {display_category(new_label)} / {new_label}")
            st.rerun()

# all detected parts
if Path(os.getenv("CV_MODEL_PATH", "models/best.pt")).exists():
    parts_cache = st.session_state.setdefault("parts", {})
    if image_id not in parts_cache:
        try:
            from cv_recognizer import detect_parts
            parts_cache[image_id] = detect_parts(image_bytes)
        except Exception as e:
            parts_cache[image_id] = ([], None)
            st.caption(f"Part detection unavailable: {e}")
    parts, annotated = parts_cache[image_id]
    st.markdown("<div class='section-t' style='margin-top:28px'>All detected parts</div>",
                unsafe_allow_html=True)
    if parts and annotated is not None:
        p1, p2 = st.columns([1.4, 1], gap="large")
        p1.image(annotated)
        rows_html = "".join(
            f"<div class='prow'><span class='sw' style='background:{p['colour']}'></span>"
            f"<span class='pl'>{html.escape(p['label'])}</span><span class='pc'>{p['confidence']}%</span></div>"
            for p in parts)
        p2.markdown(f"<div class='glass'><div class='muted' style='margin-bottom:8px'>{len(parts)} parts found "
                    f"in this photo</div>{rows_html}</div>", unsafe_allow_html=True)
    else:
        st.markdown("<div class='muted'>No individual exterior parts detected in this photo.</div>",
                    unsafe_allow_html=True)

footer()
