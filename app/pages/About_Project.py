
import streamlit as st
import pandas as pd
import plotly.graph_objects as go

st.set_page_config(
    page_title="Model Performance | ShopSmart",
    page_icon="📊",
    layout="wide"
)

# =========================================
# THEME
# =========================================

st.markdown("""
<style>
.stApp {
    background:
        radial-gradient(circle at 10% 0%,#17234a 0%,transparent 30%),
        linear-gradient(135deg,#080d1b,#0c1224 55%,#10172b);
    color:#f1f5f9;
}

.block-container {
    max-width:1450px;
    padding-top:2rem;
    padding-bottom:3rem;
}

h1,h2,h3 {
    color:#f8fafc !important;
}

p {
    color:#cbd5e1;
}

section[data-testid="stSidebar"] {
    background:linear-gradient(180deg,#10182c,#0b1222);
    border-right:1px solid rgba(148,163,184,0.12);
}

section[data-testid="stSidebar"] a[data-testid="stSidebarNavLink"] {
    border-radius:10px;
    margin:5px 0;
    padding:11px 13px;
    color:#aebbd0;
}

section[data-testid="stSidebar"] a[data-testid="stSidebarNavLink"]:hover {
    background:rgba(139,92,246,0.13);
    color:white;
}

section[data-testid="stSidebar"] a[data-testid="stSidebarNavLink"][aria-current="page"] {
    background:linear-gradient(90deg,#6d4aff,#5140b8);
    color:white;
    border:1px solid rgba(167,139,250,0.3);
}

.hero {
    background:
        radial-gradient(circle at 85% 20%,rgba(118,87,246,0.3),transparent 35%),
        linear-gradient(120deg,#171d3a,#211b4b,#172d50);
    border:1px solid rgba(139,119,255,0.25);
    border-radius:22px;
    padding:32px;
    margin-bottom:30px;
}

.hero-label {
    color:#c6b9ff;
    font-size:11px;
    font-weight:700;
    letter-spacing:1.5px;
}

.hero-title {
    color:white;
    font-size:32px;
    font-weight:800;
    margin:12px 0;
}

.hero-description {
    color:#c4cce0;
    font-size:14px;
}

.section-label {
    color:#a5b4fc;
    font-size:11px;
    font-weight:750;
    letter-spacing:1.5px;
}

.metric-card {
    background:linear-gradient(145deg,#18233d,#111a30);
    border:1px solid rgba(148,163,184,0.15);
    border-radius:16px;
    padding:20px;
    min-height:125px;
}

.metric-label {
    color:#94a3b8;
    font-size:12px;
}

.metric-value {
    color:white;
    font-size:28px;
    font-weight:800;
    margin-top:9px;
}

.metric-description {
    color:#94a3b8;
    font-size:11px;
    margin-top:7px;
}

.info-card {
    background:#141e34;
    border:1px solid rgba(148,163,184,0.14);
    border-radius:16px;
    padding:20px;
}

div[data-testid="stMetric"] {
    background:#141e34;
    border:1px solid rgba(148,163,184,0.14);
    border-radius:14px;
    padding:16px;
}

hr {
    border-color:#293650 !important;
}

.footer {
    border-top:1px solid #293650;
    padding-top:22px;
    margin-top:40px;
    color:#8997b1;
    font-size:12px;
}
</style>
""",unsafe_allow_html=True)


# =========================================
# SIDEBAR BRANDING
# =========================================

st.sidebar.markdown("""
<div style="padding:12px 8px 22px;border-bottom:1px solid rgba(148,163,184,.15);margin-bottom:20px">
    <div style="display:flex;align-items:center;gap:12px">
        <div style="background:linear-gradient(135deg,#8b5cf6,#5140b8);width:44px;height:44px;border-radius:13px;display:flex;align-items:center;justify-content:center;font-size:22px">🛍️</div>
        <div>
            <div style="color:white;font-size:20px;font-weight:800">ShopSmart</div>
            <div style="color:#8998b3;font-size:9px;letter-spacing:1.5px;font-weight:700;margin-top:4px">PURCHASE INTELLIGENCE</div>
        </div>
    </div>
</div>
""",unsafe_allow_html=True)


# =========================================
# HERO
# =========================================

st.html("""
<div class="hero">
    <div class="hero-label">SHOPSMART / MODEL ANALYTICS</div>
    <div class="hero-title">Model Performance Dashboard</div>
    <div class="hero-description">
        An evaluation of the Logistic Regression model on the
        held-out test dataset, covering classification metrics,
        prediction quality and business implications.
    </div>
</div>
""")


# =========================================
# MODEL OVERVIEW
# =========================================

st.markdown('<div class="section-label">MODEL OVERVIEW</div>',
            unsafe_allow_html=True)

a,b,c = st.columns(3)

for col,label,value,description in [
    (a,"Algorithm","Logistic Regression","Classification algorithm"),
    (b,"Test Records","2,000","Held-out evaluation dataset"),
    (c,"Decision Threshold","0.40","Purchase probability cutoff")
]:
    with col:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">{label}</div>
            <div class="metric-value" style="font-size:23px">{value}</div>
            <div class="metric-description">{description}</div>
        </div>
        """,unsafe_allow_html=True)

st.divider()


# =========================================
# EVALUATION METRICS
# =========================================

st.markdown('<div class="section-label">EVALUATION RESULTS</div>',
            unsafe_allow_html=True)

st.subheader("Model Evaluation Metrics")

metrics = [
    ("Accuracy","67.10%","Overall correct predictions"),
    ("Precision","67.06%","Purchase prediction precision"),
    ("Recall","96.76%","Actual purchasers identified"),
    ("F1 Score","0.7922","Precision-recall balance"),
    ("ROC-AUC","0.7072","Class discrimination")
]

cols = st.columns(5)

for col,(label,value,description) in zip(cols,metrics):
    with col:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
            <div class="metric-description">{description}</div>
        </div>
        """,unsafe_allow_html=True)

st.caption(
    "Metrics are from the final held-out test evaluation. "
    "Purchase is treated as the positive class."
)

st.divider()


# =========================================
# CONFUSION MATRIX
# =========================================

st.markdown('<div class="section-label">PREDICTION ANALYSIS</div>',
            unsafe_allow_html=True)

st.subheader("Confusion Matrix")

st.write(
    "The confusion matrix compares actual customer behaviour "
    "with the predictions generated by the model."
)

confusion_matrix = [
    [88,616],
    [42,1254]
]

fig = go.Figure(
    data=go.Heatmap(
        z=confusion_matrix,
        x=["No Purchase","Purchase"],
        y=["No Purchase","Purchase"],
        text=confusion_matrix,
        texttemplate="%{text}",
        textfont={"size":20,"color":"white"},
        colorscale=[
            [0,"#172554"],
            [0.5,"#4338ca"],
            [1,"#7c3aed"]
        ],
        showscale=False,
        hovertemplate=(
            "Actual: %{y}<br>"
            "Predicted: %{x}<br>"
            "Records: %{z}<extra></extra>"
        )
    )
)

fig.update_layout(
    height=420,
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(color="#cbd5e1",size=13),
    xaxis_title="Predicted Label",
    yaxis_title="Actual Label",
    margin=dict(l=20,r=20,t=20,b=20)
)

fig.update_yaxes(autorange="reversed")

st.plotly_chart(fig,use_container_width=True)


# =========================================
# CONFUSION MATRIX DETAILS
# =========================================

details = [
    ("True Negative","88","Correctly predicted no purchase"),
    ("False Positive","616","Predicted purchase, but no purchase"),
    ("False Negative","42","Missed actual purchasers"),
    ("True Positive","1,254","Correctly predicted purchase")
]

cols = st.columns(4)

for col,(label,value,description) in zip(cols,details):
    with col:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
            <div class="metric-description">{description}</div>
        </div>
        """,unsafe_allow_html=True)

st.divider()


# =========================================
# CLASSIFICATION REPORT
# =========================================

st.markdown('<div class="section-label">CLASSIFICATION DETAILS</div>',
            unsafe_allow_html=True)

st.subheader("Classification Report")

report = pd.DataFrame({
    "Class":["No Purchase","Purchase"],
    "Precision":[0.68,0.67],
    "Recall":[0.12,0.97],
    "F1 Score":[0.21,0.79],
    "Support":[704,1296]
})

st.dataframe(
    report,
    use_container_width=True,
    hide_index=True
)

st.caption(
    "The classification report values are rounded. "
    "The confusion matrix contains the underlying record counts."
)

st.divider()


# =========================================
# BUSINESS INTERPRETATION
# =========================================

st.markdown('<div class="section-label">BUSINESS INSIGHTS</div>',
            unsafe_allow_html=True)

st.subheader("What Do These Results Mean?")

left,right = st.columns(2)

with left:
    st.markdown("""
    <div class="info-card">
        <h3 style="color:#34d399">✓ Model Strengths</h3>
        <p>
        • Identifies approximately 97% of actual purchasers.<br><br>
        • Provides purchase probability estimates.<br><br>
        • Uses a preprocessing pipeline for input handling.<br><br>
        • Can support customer targeting and purchase prediction.
        </p>
    </div>
    """,unsafe_allow_html=True)

with right:
    st.markdown("""
    <div class="info-card">
        <h3 style="color:#fbbf24">! Model Limitations</h3>
        <p>
        • Only approximately 12.5% recall for non-purchasers.<br><br>
        • Produces a considerable number of false positives.<br><br>
        • ROC-AUC of 0.7072 leaves room for improvement.<br><br>
        • Predictions are estimates, not guaranteed outcomes.
        </p>
    </div>
    """,unsafe_allow_html=True)


# =========================================
# METRIC EXPLANATIONS
# =========================================

with st.expander("Understanding the evaluation metrics"):
    st.markdown("""
    **Accuracy:** Percentage of all predictions that are correct.

    **Precision:** Percentage of predicted purchasers who actually purchased.

    **Recall:** Percentage of actual purchasers identified by the model.

    **F1 Score:** Harmonic mean of precision and recall.

    **ROC-AUC:** Measures the model's ability to distinguish
    between purchasing and non-purchasing customers across thresholds.
    """)

with st.expander("Understanding the confusion matrix"):
    st.markdown("""
    | Term | Meaning |
    |---|---|
    | True Negative | Correctly predicts No Purchase |
    | False Positive | Predicts Purchase when the customer does not purchase |
    | False Negative | Predicts No Purchase when the customer purchases |
    | True Positive | Correctly predicts Purchase |
    """)


# =========================================
# FOOTER
# =========================================

st.html("""
<div class="footer">
    <strong style="color:#e4e9f5">ShopSmart</strong>
    · Sapphire IQ · Machine Learning Project
    <br>
    E-Commerce Customer Purchase Prediction
</div>
""")
