
import streamlit as st
import pandas as pd
import plotly.graph_objects as go

st.set_page_config(
    page_title="Model Performance | ShopSmart",
    page_icon="📊",
    layout="wide"
)

# =========================================
# SHOPSMART SIDEBAR DESIGN
# =========================================

st.markdown("""
<style>

/* Sidebar background */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #10182c 0%, #0b1222 100%);
    border-right: 1px solid rgba(148, 163, 184, 0.12);
}

/* Sidebar padding */
section[data-testid="stSidebar"] > div {
    padding: 1.5rem 1rem;
}

/* Navigation links */
section[data-testid="stSidebar"] a[data-testid="stSidebarNavLink"] {
    border-radius: 10px;
    margin: 5px 0;
    padding: 11px 13px;
    transition: all 0.2s ease;
    color: #aebbd0;
}

/* Hover */
section[data-testid="stSidebar"] a[data-testid="stSidebarNavLink"]:hover {
    background: rgba(139, 92, 246, 0.13);
    color: #ffffff;
}

/* Active page */
section[data-testid="stSidebar"] a[data-testid="stSidebarNavLink"][aria-current="page"] {
    background: linear-gradient(90deg, #6d4aff, #5140b8);
    color: #ffffff;
    border: 1px solid rgba(167, 139, 250, 0.3);
}

/* Navigation text */
section[data-testid="stSidebar"] a[data-testid="stSidebarNavLink"] span {
    font-weight: 600;
    font-size: 14px;
}

/* Hide default navigation divider */
section[data-testid="stSidebar"] [data-testid="stSidebarNavSeparator"] {
    display: none;
}

</style>
""", unsafe_allow_html=True)



# =========================================
# SHOPSMART SIDEBAR BRANDING
# =========================================

st.sidebar.html("""
<div style="
    padding: 12px 8px 25px 8px;
    border-bottom: 1px solid rgba(148,163,184,0.15);
    margin-bottom: 22px;
">
    <div style="
        display:flex;
        align-items:center;
        gap:12px;
    ">
        <div style="
            background:linear-gradient(135deg,#8b5cf6,#5140b8);
            width:44px;
            height:44px;
            border-radius:13px;
            display:flex;
            align-items:center;
            justify-content:center;
            font-size:22px;
        ">🛍️</div>

        <div>
            <div style="
                color:#ffffff;
                font-size:20px;
                font-weight:800;
                letter-spacing:-0.5px;
            ">ShopSmart</div>

            <div style="
                color:#8998b3;
                font-size:9px;
                letter-spacing:1.5px;
                font-weight:700;
                margin-top:4px;
            ">PURCHASE INTELLIGENCE</div>
        </div>
    </div>
</div>
""")


# =========================================
# CUSTOM CSS
# =========================================

st.markdown("""
<style>
.stApp {
    background:
        radial-gradient(circle at 10% 0%, #17234a 0%, transparent 30%),
        linear-gradient(135deg, #080d1b 0%, #0c1224 55%, #10172b 100%);
    color: #f1f5f9;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1450px;
}

h1, h2, h3 {
    color: #f8fafc !important;
}

p, label, span {
    color: #cbd5e1;
}

.metric-card {
    background: linear-gradient(145deg, #18233d, #111a30);
    border: 1px solid rgba(148,163,184,0.15);
    border-radius: 16px;
    padding: 20px;
    min-height: 125px;
    box-shadow: 0 8px 25px rgba(0,0,0,0.18);
}

.metric-label {
    color: #94a3b8;
    font-size: 13px;
    margin-bottom: 10px;
}

.metric-value {
    color: #f8fafc;
    font-size: 29px;
    font-weight: 750;
    letter-spacing: -1px;
}

.metric-sub {
    color: #94a3b8;
    font-size: 12px;
    margin-top: 6px;
}

.hero {
    background: linear-gradient(120deg, #18264b, #24204c);
    border: 1px solid rgba(139,92,246,0.25);
    border-radius: 22px;
    padding: 28px 32px;
    margin-bottom: 25px;
}

.hero-tag {
    color: #a5b4fc;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 2px;
    text-transform: uppercase;
}

.hero-title {
    color: #ffffff;
    font-size: 31px;
    font-weight: 800;
    margin: 8px 0;
}

.hero-description {
    color: #cbd5e1;
    font-size: 14px;
    max-width: 800px;
}

.section-label {
    color: #a5b4fc;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 1.5px;
    text-transform: uppercase;
}

.info-card {
    background: #141e34;
    border: 1px solid rgba(148,163,184,0.14);
    border-radius: 16px;
    padding: 20px;
}

.info-card h3 {
    font-size: 18px;
    margin-bottom: 12px;
}

.info-card p {
    color: #aebbd0;
    font-size: 14px;
    line-height: 1.7;
}

.footer {
    text-align: center;
    color: #64748b;
    font-size: 12px;
    padding-top: 25px;
}

div[data-testid="stMetric"] {
    background: #141e34;
    border: 1px solid rgba(148,163,184,0.14);
    padding: 15px;
    border-radius: 14px;
}
</style>
""", unsafe_allow_html=True)


# =========================================
# HERO SECTION
# =========================================

st.html("""
<div class="hero">
    <div class="hero-tag">ShopSmart / Model Analytics</div>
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

st.write("")

a, b, c = st.columns(3)

with a:
    st.markdown("""
    <div class="metric-card">
        <div class="metric-label">Algorithm</div>
        <div class="metric-value" style="font-size:23px">
            Logistic Regression
        </div>
        <div class="metric-sub">Classification algorithm</div>
    </div>
    """, unsafe_allow_html=True)

with b:
    st.markdown("""
    <div class="metric-card">
        <div class="metric-label">Test Records</div>
        <div class="metric-value">2,000</div>
        <div class="metric-sub">Held-out evaluation dataset</div>
    </div>
    """, unsafe_allow_html=True)

with c:
    st.markdown("""
    <div class="metric-card">
        <div class="metric-label">Decision Threshold</div>
        <div class="metric-value">0.40</div>
        <div class="metric-sub">Purchase probability cutoff</div>
    </div>
    """, unsafe_allow_html=True)

st.write("")
st.divider()


# =========================================
# PERFORMANCE METRICS
# =========================================

st.markdown('<div class="section-label">EVALUATION RESULTS</div>',
            unsafe_allow_html=True)

st.subheader("Model Evaluation Metrics")

metrics = [
    ("Accuracy", "67.10%", "Overall correct predictions"),
    ("Precision", "67.06%", "Purchase prediction precision"),
    ("Recall", "96.76%", "Actual purchasers identified"),
    ("F1 Score", "0.7922", "Precision-recall balance"),
    ("ROC-AUC", "0.7072", "Class discrimination"),
]

cols = st.columns(5)

for col, (label, value, description) in zip(cols, metrics):
    with col:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
            <div class="metric-sub">{description}</div>
        </div>
        """, unsafe_allow_html=True)

st.caption(
    "Metrics are from the final held-out test evaluation. "
    "Purchase is treated as the positive class."
)

st.write("")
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
    [88, 616],
    [42, 1254]
]

fig = go.Figure(
    data=go.Heatmap(
        z=confusion_matrix,
        x=["No Purchase", "Purchase"],
        y=["No Purchase", "Purchase"],
        text=confusion_matrix,
        texttemplate="%{text}",
        textfont={"size": 20, "color": "white"},
        colorscale=[
            [0, "#172554"],
            [0.5, "#4338ca"],
            [1, "#7c3aed"]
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
    font=dict(color="#cbd5e1", size=13),
    xaxis_title="Predicted Label",
    yaxis_title="Actual Label",
    margin=dict(l=20, r=20, t=20, b=20)
)

fig.update_yaxes(autorange="reversed")

st.plotly_chart(fig, use_container_width=True)

# Confusion matrix explanation

t1, t2, t3, t4 = st.columns(4)

for col, label, value, description in [
    (t1, "True Negative", "88", "Correctly predicted no purchase"),
    (t2, "False Positive", "616", "Predicted purchase, but no purchase"),
    (t3, "False Negative", "42", "Missed actual purchasers"),
    (t4, "True Positive", "1,254", "Correctly predicted purchase"),
]:
    with col:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
            <div class="metric-sub">{description}</div>
        </div>
        """, unsafe_allow_html=True)

st.write("")
st.divider()


# =========================================
# CLASSIFICATION REPORT
# =========================================

st.markdown('<div class="section-label">CLASSIFICATION DETAILS</div>',
            unsafe_allow_html=True)

st.subheader("Classification Report")

report = pd.DataFrame({
    "Class": ["No Purchase", "Purchase"],
    "Precision": [0.68, 0.67],
    "Recall": [0.12, 0.97],
    "F1 Score": [0.21, 0.79],
    "Support": [704, 1296]
})

st.dataframe(
    report,
    use_container_width=True,
    hide_index=True,
    column_config={
        "Precision": st.column_config.ProgressColumn(
            "Precision",
            min_value=0,
            max_value=1,
            format="%.2f"
        ),
        "Recall": st.column_config.ProgressColumn(
            "Recall",
            min_value=0,
            max_value=1,
            format="%.2f"
        ),
        "F1 Score": st.column_config.ProgressColumn(
            "F1 Score",
            min_value=0,
            max_value=1,
            format="%.2f"
        )
    }
)

st.write("")
st.divider()


# =========================================
# BUSINESS INTERPRETATION
# =========================================

st.markdown('<div class="section-label">BUSINESS INSIGHTS</div>',
            unsafe_allow_html=True)

st.subheader("What Do These Results Mean?")

left, right = st.columns(2)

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
    """, unsafe_allow_html=True)

with right:
    st.markdown("""
    <div class="info-card">
        <h3 style="color:#fbbf24">! Model Limitations</h3>
        <p>
            • Only approximately 12% recall for non-purchasers.<br><br>
            • Produces a considerable number of false positives.<br><br>
            • ROC-AUC of 0.7072 leaves room for improvement.<br><br>
            • Predictions are estimates, not guaranteed outcomes.
        </p>
    </div>
    """, unsafe_allow_html=True)


# =========================================
# METRIC EXPLANATIONS
# =========================================

st.write("")

with st.expander("Understanding the evaluation metrics"):

    st.markdown("""
    **Accuracy**

    Percentage of all predictions that are correct.

    **Precision**

    Percentage of customers predicted to purchase who actually purchased.

    **Recall**

    Percentage of actual purchasers correctly identified by the model.

    **F1 Score**

    Harmonic mean of precision and recall.

    **ROC-AUC**

    Measures how well the model distinguishes between purchasing
    and non-purchasing customers across different thresholds.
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

st.markdown("""
<div class="footer">
    <p>ShopSmart · Sapphire IQ · Machine Learning Project</p>
    <p>E-Commerce Customer Purchase Prediction</p>
</div>
""", unsafe_allow_html=True)
