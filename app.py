"""
app.py  –  AgriGuard AI · Crop Disease Detection
Author  : Saket Raj
Course  : B.Tech AIML
College : BMS College of Engineering
Run     : streamlit run app.py
"""

import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd

from prediction     import predict_top3
from disease_info   import get_disease_info
from recommendation import get_recommendation
from utils          import (
    validate_image, save_prediction, load_history,
    get_dashboard_stats, severity_color, format_confidence_color,
)

# ── Page config ────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="AgriGuard AI – Crop Disease Detection",
    page_icon="🌿", layout="wide",
    initial_sidebar_state="expanded",
)

# ── Theme CSS (colours / fonts only – no custom HTML components) ───────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] { font-family: 'Inter', sans-serif !important; }

/* ── Hide Streamlit chrome ── */
#MainMenu, footer, header[data-testid="stHeader"] { visibility: hidden; height: 0 !important; }

/* ── App background ── */
.stApp {
    background: linear-gradient(160deg, #061209 0%, #091c0e 50%, #061209 100%) !important;
}
.block-container { padding-top: 2rem !important; max-width: 1200px !important; }

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background: #040d06 !important;
    border-right: 1px solid #1a3d22 !important;
}
[data-testid="stSidebar"] * { color: #7dd49a !important; }
[data-testid="stSidebar"] [data-testid="stRadio"] label {
    border-radius: 8px;
    padding: 0.5rem 0.8rem !important;
    transition: background 0.2s;
}
[data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
    background: rgba(34,197,94,0.12) !important;
}

/* ── Text / headings ── */
h1 { color: #4ade80 !important; font-weight: 800 !important; }
h2 { color: #86efac !important; font-weight: 700 !important; }
h3 { color: #bbf7d0 !important; font-weight: 600 !important; }
p, li, label { color: #a3d9b1 !important; }

/* ── Metric cards ── */
[data-testid="stMetric"] {
    background: rgba(20,53,29,0.6);
    border: 1px solid #1f5c2a;
    border-radius: 14px;
    padding: 1rem 1.2rem;
    transition: transform 0.2s;
}
[data-testid="stMetric"]:hover { transform: translateY(-3px); }
[data-testid="stMetricValue"] { color: #34d399 !important; font-weight: 800 !important; }
[data-testid="stMetricLabel"] { color: #6ee7b7 !important; }

/* ── Primary button ── */
.stButton > button {
    background: linear-gradient(135deg, #15803d, #22c55e) !important;
    color: #fff !important;
    border: none !important;
    border-radius: 10px !important;
    font-weight: 700 !important;
    padding: 0.6rem 1.8rem !important;
    box-shadow: 0 4px 18px rgba(34,197,94,0.35) !important;
    transition: all 0.2s !important;
}
.stButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 6px 24px rgba(34,197,94,0.55) !important;
}

/* ── File uploader ── */
[data-testid="stFileUploader"] {
    background: rgba(20,53,29,0.4);
    border: 2px dashed #22c55e;
    border-radius: 14px;
}

/* ── Progress bar ── */
.stProgress > div > div > div {
    background: linear-gradient(90deg, #15803d, #22c55e) !important;
}

/* ── Divider ── */
hr { border-color: #1a3d22 !important; }

/* ── Expander ── */
[data-testid="stExpander"] {
    background: rgba(20,53,29,0.4) !important;
    border: 1px solid #1f5c2a !important;
    border-radius: 12px !important;
}

/* ── DataFrame ── */
[data-testid="stDataFrame"] {
    border: 1px solid #1f5c2a;
    border-radius: 12px;
    overflow: hidden;
}

/* ── Alert ── */
.stAlert { border-radius: 10px !important; }
</style>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────────────────────────
# SIDEBAR
# ─────────────────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🌿 AgriGuard AI")
    st.caption("Crop Disease Intelligence · v2.0")
    st.markdown("---")
    app_mode = st.radio(
        "Navigate",
        ["🏠 Home", "🔍 Disease Detection", "📊 Dashboard",
         "📜 Prediction History", "📖 About Project"],
        index=0,
    )
    st.markdown("---")
    st.caption("38 Classes · 98.7% Val. Accuracy\nCNN · TensorFlow 2.21")
    st.info("📸 Upload a clear, well-lit single leaf photo for best results.")


# ─────────────────────────────────────────────────────────────────────────────
# PAGE 1 – HOME
# ─────────────────────────────────────────────────────────────────────────────
if app_mode == "🏠 Home":

    # Hero area – native Streamlit only
    st.markdown("# 🌿 AgriGuard AI")
    st.markdown("### Intelligent Crop Disease Detection powered by Deep Learning")
    st.markdown(
        "*Upload a leaf photo · Get instant AI diagnosis · Know your treatment options*"
    )
    st.markdown("---")

    # Stats row
    s1, s2, s3, s4 = st.columns(4)
    s1.metric("🎯 Val. Accuracy", "98.7%")
    s2.metric("🌱 Disease Classes", "38")
    s3.metric("🖼️ Training Images", "70,295")
    s4.metric("⚡ Inference Time", "< 2 sec")

    st.markdown("---")
    st.markdown("### 🚀 How It Works")

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.info("**📸 Step 1 — Capture**\n\nTake a clear photo of a plant leaf in good natural light.")
    with c2:
        st.info("**⬆️ Step 2 — Upload**\n\nGo to **Disease Detection** and upload your JPG or PNG image.")
    with c3:
        st.info("**🤖 Step 3 — Analyse**\n\nThe CNN model classifies the image across 38 disease classes.")
    with c4:
        st.info("**📋 Step 4 — Results**\n\nView top-3 predictions, severity, and treatment guidance.")

    st.markdown("---")
    st.markdown("### ✨ Features")

    f1, f2 = st.columns(2)
    with f1:
        st.success(
            "🎯 **Top-3 Predictions** with confidence scores\n\n"
            "📚 **Disease Database** — 38 classes with descriptions\n\n"
            "💊 **Treatment Guide** — chemical, organic & prevention\n\n"
            "⚠️ **Severity Levels** — Low / Medium / High"
        )
    with f2:
        st.success(
            "📊 **Analytics Dashboard** — Plotly charts\n\n"
            "📜 **Prediction History** — CSV log with download\n\n"
            "🌿 **Healthy Plant Tips** — best farming practices\n\n"
            "🛡️ **Input Validation** — size, type & integrity checks"
        )

    st.markdown("---")
    st.markdown(
        "> 👉 Select **Disease Detection** from the sidebar to start analysing your crops."
    )


# ─────────────────────────────────────────────────────────────────────────────
# PAGE 2 – DISEASE DETECTION
# ─────────────────────────────────────────────────────────────────────────────
elif app_mode == "🔍 Disease Detection":

    st.markdown("# 🔍 Crop Disease Analysis")
    st.markdown("Upload a plant leaf image to receive an AI-powered diagnosis.")
    st.markdown("---")

    # Step 1
    st.markdown("#### 📤 Step 1 — Upload Image")
    uploaded_file = st.file_uploader(
        "Choose a plant leaf image (JPG / PNG, max 10 MB)",
        type=["jpg", "jpeg", "png"],
        help="Best results: single leaf, sharp focus, natural light, leaf fills most of the frame.",
        key="leaf_uploader",
    )

    if uploaded_file is not None:
        is_valid, err_msg = validate_image(uploaded_file)

        if not is_valid:
            st.error(err_msg)
        else:
            # Step 2 – preview
            st.markdown("#### 🖼️ Step 2 — Preview")
            col_img, col_check = st.columns([2, 3])
            with col_img:
                st.image(uploaded_file, use_container_width=True,
                         caption=f"{uploaded_file.name}  ·  {uploaded_file.size/1024:.1f} KB")
            with col_check:
                st.markdown("**✅ Upload Checklist**")
                st.markdown(
                    "- Single leaf visible in frame\n"
                    "- Image is sharp and in focus\n"
                    "- Good natural lighting\n"
                    "- Leaf fills ≥ 60% of the frame\n"
                    "- No heavy shadows or glare"
                )

            st.markdown("---")

            # Step 3 – analyse
            st.markdown("#### 🧠 Step 3 — Run AI Analysis")
            if st.button("🚀 Start Disease Analysis", type="primary"):

                prediction_error = None
                top3 = None

                with st.spinner("Analysing leaf with CNN model…"):
                    try:
                        top3 = predict_top3(uploaded_file)
                    except FileNotFoundError as e:
                        prediction_error = f"**Model Error**: {e}"
                    except Exception as e:
                        prediction_error = f"**Prediction Error**: {e}"

                if prediction_error:
                    st.error(prediction_error)

                elif top3:
                    top1 = top3[0]
                    save_prediction(
                        disease=top1["disease"], plant=top1["plant"],
                        confidence=top1["confidence"], is_healthy=top1["is_healthy"],
                    )

                    st.markdown("---")

                    # Result banner
                    if top1["is_healthy"]:
                        st.success(
                            f"## 🎉 Healthy Plant Detected!\n\n"
                            f"Your **{top1['plant']}** appears to be in excellent health. "
                            f"No disease was detected."
                        )
                    else:
                        st.error(
                            f"## ⚠️ Disease Detected\n\n"
                            f"**{top1['disease']}** found on your **{top1['plant']}** plant. "
                            f"Review the information below and take action."
                        )

                    # Top-3 predictions
                    st.markdown("---")
                    st.markdown("### 🏆 Top-3 Predictions")
                    rank_labels = {1: "🥇 #1", 2: "🥈 #2", 3: "🥉 #3"}

                    for pred in top3:
                        pct = pred["confidence"]
                        col_rank, col_name, col_pct = st.columns([1, 5, 2])
                        col_rank.markdown(f"**{rank_labels[pred['rank']]}**")
                        col_name.markdown(f"**{pred['class_name']}**")
                        col_pct.markdown(f"**{pct:.2f}%**")
                        st.progress(int(pct))

                    st.caption(
                        "📌 Percentages are softmax probabilities across all 38 classes."
                    )

                    # Disease info
                    info    = get_disease_info(top1["class_name"])
                    recom   = get_recommendation(top1["class_name"])
                    sev     = info.get("severity", "Unknown")
                    sev_icon = {"None": "🟢", "Low": "🟡", "Medium": "🟠", "High": "🔴"}.get(sev, "⚪")

                    st.markdown("---")
                    st.markdown("### 📚 Disease Information")

                    d1, d2 = st.columns([3, 1])
                    with d1:
                        st.markdown(f"**{top1['class_name']}**")
                        st.markdown(info.get("description", "N/A"))
                        st.markdown(f"**Primary Cause:** {info.get('causes', 'N/A')}")
                    with d2:
                        st.metric("Severity", f"{sev_icon} {sev}")

                    if info.get("symptoms"):
                        st.markdown("**🔬 Symptoms:**")
                        for s in info["symptoms"]:
                            st.markdown(f"  - {s}")

                    if info.get("best_practices") and top1["is_healthy"]:
                        st.markdown("**🌱 Best Practices:**")
                        for bp in info["best_practices"]:
                            st.markdown(f"  - {bp}")

                    # Treatment
                    if not top1["is_healthy"]:
                        st.markdown("---")
                        st.markdown("### 💊 Treatment Recommendations")

                        t1, t2, t3 = st.columns(3)
                        with t1:
                            st.info(f"**🧪 Primary Treatment**\n\n{recom.get('treatment', 'N/A')}")
                        with t2:
                            st.warning(
                                f"**💉 Chemical Option**\n\n{recom.get('pesticide', 'N/A')}\n\n"
                                f"*⚠️ Follow label instructions.*"
                            )
                        with t3:
                            st.success(f"**🌿 Organic Alternative**\n\n{recom.get('organic', 'N/A')}")

                        prevention = recom.get("prevention", [])
                        if prevention:
                            st.markdown("**🛡️ Prevention Methods:**")
                            for p in prevention:
                                st.markdown(f"  - {p}")

                    st.markdown("---")
                    st.success("✅ Analysis complete! Results saved to Prediction History.")

    else:
        st.info("⬆️ Upload a leaf image above to begin disease analysis.")


# ─────────────────────────────────────────────────────────────────────────────
# PAGE 3 – DASHBOARD
# ─────────────────────────────────────────────────────────────────────────────
elif app_mode == "📊 Dashboard":

    st.markdown("# 📊 Analytics Dashboard")
    st.markdown("Visual overview of all predictions in this session.")
    st.markdown("---")

    df    = load_history()
    stats = get_dashboard_stats(df)

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("🔍 Total Predictions",  stats["total"])
    m2.metric("🌿 Healthy",            stats["healthy"])
    m3.metric("🦠 Diseased",           stats["diseased"])
    m4.metric("🏆 Most Common",        stats["top_disease"])

    st.markdown("---")

    if stats["total"] == 0:
        st.info("No predictions yet. Go to **Disease Detection** to run your first analysis.")
    else:
        LAYOUT = dict(
            paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#86efac", family="Inter"),
            margin=dict(t=30, b=20, l=20, r=20),
        )

        col1, col2 = st.columns(2)
        with col1:
            st.markdown("#### Healthy vs Diseased")
            fig_pie = go.Figure(data=[go.Pie(
                labels=["Healthy", "Diseased"],
                values=[stats["healthy"], stats["diseased"]],
                hole=0.45,
                marker=dict(colors=["#22c55e", "#ef4444"],
                            line=dict(color="#061209", width=3)),
                textfont=dict(size=13, color="white"),
            )])
            fig_pie.update_layout(**LAYOUT, height=320,
                                  legend=dict(font=dict(color="#86efac")))
            st.plotly_chart(fig_pie, use_container_width=True)

        with col2:
            if stats["diseased"] > 0 and len(stats["disease_counts"]) > 0:
                st.markdown("#### Top Detected Diseases")
                top10 = stats["disease_counts"].head(10).reset_index()
                top10.columns = ["Disease", "Count"]
                fig_bar = px.bar(
                    top10, x="Count", y="Disease", orientation="h",
                    text="Count",
                    color="Count",
                    color_continuous_scale=["#15803d", "#22c55e", "#a3e635", "#ef4444"],
                )
                fig_bar.update_layout(**LAYOUT, height=320,
                    yaxis=dict(autorange="reversed", tickfont=dict(color="#86efac"),
                               gridcolor="rgba(34,197,94,0.1)"),
                    xaxis=dict(tickfont=dict(color="#86efac"),
                               gridcolor="rgba(34,197,94,0.1)"),
                    coloraxis_showscale=False)
                fig_bar.update_traces(textposition="outside",
                                      textfont=dict(color="white"))
                st.plotly_chart(fig_bar, use_container_width=True)
            else:
                st.info("No disease predictions to chart yet.")

        st.markdown("#### Confidence Score Timeline")
        if len(df) >= 2:
            dft = df.copy()
            dft["#"] = range(1, len(dft) + 1)
            fig_line = px.line(dft, x="#", y="Confidence (%)", markers=True,
                               color_discrete_sequence=["#22c55e"])
            fig_line.update_traces(line=dict(width=2.5),
                                   marker=dict(size=8, color="#86efac",
                                               line=dict(color="#22c55e", width=2)))
            fig_line.update_layout(**LAYOUT, height=280,
                xaxis=dict(title="Prediction #", tickfont=dict(color="#86efac"),
                           gridcolor="rgba(34,197,94,0.1)"),
                yaxis=dict(title="Confidence (%)", tickfont=dict(color="#86efac"),
                           gridcolor="rgba(34,197,94,0.1)", range=[0, 100]))
            st.plotly_chart(fig_line, use_container_width=True)
        else:
            st.info("Run at least 2 predictions to see the confidence timeline.")


# ─────────────────────────────────────────────────────────────────────────────
# PAGE 4 – PREDICTION HISTORY
# ─────────────────────────────────────────────────────────────────────────────
elif app_mode == "📜 Prediction History":

    st.markdown("# 📜 Prediction History")
    st.markdown("Complete log of all disease analyses in this session.")
    st.markdown("---")

    df = load_history()

    if df.empty:
        st.info("No predictions recorded yet. Run an analysis on the **Disease Detection** page.")
    else:
        s1, s2, s3 = st.columns(3)
        s1.metric("Total Records",  len(df))
        s2.metric("Avg Confidence", f"{df['Confidence (%)'].mean():.1f}%")
        s3.metric("Healthy Rate",   f"{(df['Healthy']=='Yes').mean()*100:.0f}%")

        st.markdown("---")

        fc1, fc2 = st.columns([3, 1])
        with fc1:
            search = st.text_input("🔍 Filter by disease or plant name")
        with fc2:
            show_only = st.selectbox("Filter status", ["All", "Healthy only", "Diseased only"])

        filtered = df.copy()
        if search:
            mask = (filtered["Disease"].str.contains(search, case=False, na=False) |
                    filtered["Plant"].str.contains(search, case=False, na=False))
            filtered = filtered[mask]
        if show_only == "Healthy only":
            filtered = filtered[filtered["Healthy"] == "Yes"]
        elif show_only == "Diseased only":
            filtered = filtered[filtered["Healthy"] == "No"]

        st.caption(f"Showing {len(filtered)} of {len(df)} records")

        display = filtered.sort_values("Timestamp", ascending=False).reset_index(drop=True)
        st.dataframe(
            display, use_container_width=True, hide_index=True,
            column_config={
                "Timestamp":       st.column_config.TextColumn("⏰ Timestamp"),
                "Plant":           st.column_config.TextColumn("🌱 Plant"),
                "Disease":         st.column_config.TextColumn("🦠 Disease"),
                "Confidence (%)":  st.column_config.NumberColumn("🎯 Confidence", format="%.2f %%"),
                "Healthy":         st.column_config.TextColumn("✅ Healthy?"),
            },
        )

        st.download_button(
            "⬇️ Download as CSV",
            data=display.to_csv(index=False).encode("utf-8"),
            file_name="agriguard_prediction_history.csv",
            mime="text/csv",
        )


# ─────────────────────────────────────────────────────────────────────────────
# PAGE 5 – ABOUT PROJECT
# ─────────────────────────────────────────────────────────────────────────────
elif app_mode == "📖 About Project":

    st.markdown("# 📖 About This Project")
    st.markdown("---")

    st.markdown("### 👨‍💻 Developer")
    a1, a2 = st.columns([1, 3])
    with a1:
        st.metric("Student", "Saket Raj")
    with a2:
        st.info(
            "**Saket Raj** · B.Tech AIML  \n"
            "BMS College of Engineering  \n"
            "Mini-Project · 2024–2025"
        )

    st.markdown("---")
    st.markdown("### 🌐 Project Overview")
    st.markdown(
        "**AgriGuard AI** is an end-to-end deep learning system for automated plant disease "
        "detection from leaf images. It uses a custom 16-layer CNN trained on the PlantVillage "
        "dataset to classify 38 disease conditions with **98.7% validation accuracy**."
    )

    st.markdown("---")

    with st.expander("🛠️ Tech Stack"):
        c1, c2 = st.columns(2)
        with c1:
            st.markdown("""
| Component | Technology |
|---|---|
| Language | Python 3.13 |
| Deep Learning | TensorFlow 2.21 / Keras |
| Image Processing | PIL / NumPy |
| Web Interface | Streamlit 1.57 |
""")
        with c2:
            st.markdown("""
| Component | Technology |
|---|---|
| Data Handling | Pandas 3.x |
| Visualisation | Plotly 6.x |
| Storage | CSV (flat file) |
| Model Format | .keras |
""")

    with st.expander("🧠 CNN Architecture"):
        st.code("""
Input (128×128×3)
  Conv2D(32)  → ReLU → MaxPool(2×2)
  Conv2D(64)  → ReLU → MaxPool(2×2)
  Conv2D(128) → ReLU → MaxPool(2×2)
  Conv2D(256) → ReLU → MaxPool(2×2)
  Flatten
  Dense(512, ReLU) + Dropout(0.5)
  Dense(38, Softmax)  ← Output

Optimiser : Adam (lr=0.0001)
Loss      : Categorical Cross-Entropy
Epochs    : 50  |  Batch : 32
Val. Acc  : 98.7%
""", language="text")

    with st.expander("📊 Dataset"):
        st.markdown("""
| Attribute | Details |
|---|---|
| Source | PlantVillage (Penn State / Kaggle) |
| Total Images | 87,000+ |
| Classes | 38 (26 diseases + 12 healthy) |
| Training | 70,295 images (80%) |
| Validation | 17,572 images (20%) |
| Augmentation | Flip, Rotation, Zoom, Brightness |
""")

    with st.expander("🔭 Future Scope"):
        st.markdown("""
1. Transfer Learning (EfficientNet-B4) for higher accuracy  
2. Grad-CAM heatmaps to visualise predictions  
3. TensorFlow Lite build for offline Android use  
4. Hindi / Kannada multilingual interface for rural farmers  
5. Expand to rice, wheat, sugarcane, and cotton diseases  
""")

    st.markdown("---")
    st.caption(
        "© 2024–2025 AgriGuard AI · B.Tech AIML Mini-Project · "
        "BMS College of Engineering · Built with TensorFlow & Streamlit"
    )
