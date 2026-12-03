
import streamlit as st
import pandas as pd
import joblib
import plotly.graph_objects as go

from pathlib import Path
from datetime import datetime


# =========================================================
# 1. PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="ShopSmart | Customer Intelligence",
    page_icon="🛍️",
    layout="wide",
    initial_sidebar_state="expanded"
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


# Sidebar branding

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


# =========================================================
# 2. PROJECT PATHS AND MODEL
# =========================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

MODEL_PATH = (
    PROJECT_ROOT / "models" / "ecommerce_purchase_model.pkl"
)


@st.cache_resource
def load_model():
    artifact = joblib.load(MODEL_PATH)

    required_keys = {"model", "threshold", "features"}

    if not required_keys.issubset(artifact.keys()):
        raise ValueError(
            "Model artifact must contain model, threshold and features."
        )

    return artifact


try:
    artifact = load_model()

    model = artifact["model"]
    threshold = float(artifact["threshold"])
    feature_names = list(artifact["features"])

except Exception as e:
    st.error(f"Unable to load trained model: {e}")
    st.stop()


# =========================================================
# 3. SESSION STATE
# =========================================================

if "prediction_history" not in st.session_state:
    st.session_state.prediction_history = []

if "last_prediction" not in st.session_state:
    st.session_state.last_prediction = None


# =========================================================
# 4. CUSTOM CSS
# =========================================================

st.markdown("""
<style>

/* GLOBAL */

.stApp {
    background: #0B1020;
    color: #F0F3FA;
}

.block-container {
    max-width: 1450px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* HIDE DEFAULT BRANDING */

#MainMenu {
    visibility: hidden;
}

footer {
    visibility: hidden;
}

header[data-testid="stHeader"] {
    background: transparent;
}

/* SIDEBAR */

section[data-testid="stSidebar"] {
    background: #10172A;
    border-right: 1px solid #222B43;
}

section[data-testid="stSidebar"] h1 {
    color: #FFFFFF;
    font-weight: 800;
}

/* HERO */

.hero {
    padding: 38px;
    border-radius: 22px;
    background:
        radial-gradient(
            circle at 85% 20%,
            rgba(118, 87, 246, 0.35),
            transparent 35%
        ),
        linear-gradient(
            120deg,
            #171D3A,
            #211B4B,
            #172D50
        );
    border: 1px solid rgba(139, 119, 255, 0.25);
    margin-bottom: 32px;
}

.hero-label {
    display: inline-block;
    background: rgba(118, 87, 246, 0.18);
    color: #C6B9FF;
    border: 1px solid rgba(157, 137, 255, 0.3);
    border-radius: 30px;
    padding: 7px 14px;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1.2px;
    margin-bottom: 16px;
}

.hero h1 {
    color: #FFFFFF !important;
    font-size: 44px !important;
    font-weight: 800 !important;
    letter-spacing: -1.5px;
    margin: 0;
}

.hero p {
    color: #C4CCE0;
    font-size: 15px;
    margin-top: 12px;
    max-width: 700px;
    line-height: 1.8;
}

.hero-bottom {
    margin-top: 24px;
    display: flex;
    flex-wrap: wrap;
    gap: 10px;
}

.hero-chip {
    padding: 8px 13px;
    background: rgba(255,255,255,0.07);
    color: #E3E8F5;
    border: 1px solid rgba(255,255,255,0.10);
    border-radius: 30px;
    font-size: 11px;
}

/* SECTION HEADINGS */

.section-heading {
    font-size: 22px;
    font-weight: 750;
    color: #F4F6FC;
    margin-bottom: 5px;
}

.section-description {
    color: #8D9AB5;
    font-size: 13px;
    margin-bottom: 22px;
}

/* FORM */

div[data-testid="stForm"] {
    background: #11192C;
    border: 1px solid #26324B;
    border-radius: 18px;
    padding: 24px;
}

div[data-testid="stWidgetLabel"] p {
    color: #C7D0E3;
    font-weight: 600;
    font-size: 13px;
}

div[data-baseweb="select"] > div,
div[data-baseweb="input"] > div {
    background: #1A243A;
    border: 1px solid #303C56;
    border-radius: 9px;
}

/* BUTTONS */

div.stButton > button,
div.stFormSubmitButton > button {
    background: linear-gradient(110deg, #7657F6, #5940D5);
    color: white;
    border: 1px solid #8A72FF;
    border-radius: 10px;
    min-height: 46px;
    font-weight: 700;
}

div.stButton > button:hover,
div.stFormSubmitButton > button:hover {
    background: linear-gradient(110deg, #8A72FF, #694FF0);
    color: white;
}

/* METRIC CARDS */

div[data-testid="stMetric"] {
    background: #141D32;
    border: 1px solid #293650;
    border-radius: 15px;
    padding: 17px 19px;
}

div[data-testid="stMetricLabel"] {
    color: #9DAAC4;
}

div[data-testid="stMetricValue"] {
    color: #F5F7FF;
    font-weight: 750;
}

/* RESULT CARDS */

.result-card {
    padding: 25px;
    border-radius: 17px;
    min-height: 270px;
    margin-top: 12px;
}

.result-success {
    background: linear-gradient(
        120deg,
        rgba(17, 105, 83, 0.25),
        rgba(20, 45, 64, 0.7)
    );
    border: 1px solid #217E69;
}

.result-warning {
    background: linear-gradient(
        120deg,
        rgba(158, 99, 30, 0.22),
        rgba(60, 48, 42, 0.7)
    );
    border: 1px solid #A87539;
}

.result-label {
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 1px;
    margin-bottom: 15px;
}

.result-title {
    color: #FFFFFF;
    font-size: 23px;
    font-weight: 800;
    margin-bottom: 12px;
}

.result-description {
    color: #C4D0E0;
    font-size: 14px;
    line-height: 1.7;
}

.result-value {
    font-size: 34px;
    font-weight: 800;
    margin-top: 25px;
}

.muted-text {
    color: #8290AB;
    font-size: 12px;
}

/* DIVIDERS */

hr {
    border-color: #27324A !important;
    margin-top: 28px !important;
    margin-bottom: 28px !important;
}

/* DATAFRAME */

div[data-testid="stDataFrame"] {
    border: 1px solid #293650;
    border-radius: 12px;
    overflow: hidden;
}

/* FOOTER */

.footer {
    border-top: 1px solid #293650;
    padding-top: 24px;
    margin-top: 40px;
    color: #8997B1;
    font-size: 12px;
}

@media(max-width: 768px) {
    .hero {
        padding: 24px;
    }

    .hero h1 {
        font-size: 34px !important;
    }
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# 5. SIDEBAR
# =========================================================

with st.sidebar:

    st.html("""
    <div style="padding:10px 0 18px 0;">
        <div style="
            font-size:27px;
            font-weight:850;
            color:white;">
            🛍️ ShopSmart
        </div>

        <div style="
            color:#8F9CB8;
            font-size:11px;
            margin-top:6px;
            letter-spacing:0.5px;">
            CUSTOMER INTELLIGENCE PLATFORM
        </div>
    </div>
    """)

    st.divider()

    st.markdown("### MODEL STATUS")

    st.html("""
    <div style="
        background:rgba(33,200,164,0.09);
        border:1px solid rgba(33,200,164,0.25);
        border-radius:10px;
        padding:12px;
        color:#49D7B2;
        font-size:13px;
        font-weight:650;">
        ● Model loaded successfully
    </div>
    """)

    st.write("")

    st.caption("ALGORITHM")
    st.markdown("**Logistic Regression**")

    st.caption("LEARNING TYPE")
    st.markdown("**Supervised Learning**")

    st.caption("CLASSIFICATION")
    st.markdown("**Binary Classification**")

    st.caption("DECISION THRESHOLD")

    st.metric(
        "Purchase Threshold",
        f"{threshold:.0%}"
    )

    st.divider()

    st.markdown("### SESSION OVERVIEW")

    history_count = len(
        st.session_state.prediction_history
    )

    st.metric("Total Predictions", history_count)

    if history_count:

        purchases = sum(
            item["Prediction"] == "Purchase"
            for item in st.session_state.prediction_history
        )

        st.metric("Predicted Purchases", purchases)

    st.divider()

    st.caption("POWERED BY")
    st.markdown("**Python · Scikit-learn · Streamlit**")

    st.caption("Sapphire IQ | ML Project")


# =========================================================
# 6. HERO SECTION
# =========================================================

st.html("""
<div class="hero">

    <div class="hero-label">
        AI-POWERED CUSTOMER INTELLIGENCE
    </div>

    <h1>ShopSmart.</h1>

    <p>
        Understand customer behaviour. Predict purchasing
        decisions. Make smarter business decisions with
        Machine Learning.
    </p>

    <div class="hero-bottom">
        <span class="hero-chip">✦ Logistic Regression</span>
        <span class="hero-chip">✦ Predictive Analytics</span>
        <span class="hero-chip">✦ E-Commerce Intelligence</span>
    </div>

</div>
""")


# =========================================================
# 7. CUSTOMER FORM HEADER
# =========================================================

st.markdown(
    """
    <div class="section-heading">Customer Profile</div>
    <div class="section-description">
        Enter customer information to estimate the probability
        of completing a purchase.
    </div>
    """,
    unsafe_allow_html=True
)


# =========================================================
# 8. CUSTOMER INPUT FORM
# =========================================================

with st.form("customer_prediction_form"):

    # CUSTOMER DEMOGRAPHICS

    st.markdown("### 01 / Customer Demographics")

    st.caption(
        "Basic customer profile and shopping preferences."
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        age = st.number_input(
            "Age",
            min_value=18,
            max_value=74,
            value=34
        )

    with col2:
        gender = st.selectbox(
            "Gender",
            ["Female", "Male", "Other"]
        )

    with col3:
        membership = st.selectbox(
            "Membership Type",
            ["New", "Regular", "Premium"]
        )

    col4, col5, col6 = st.columns(3)

    with col4:
        device = st.selectbox(
            "Device Type",
            ["Desktop", "Mobile", "Tablet"]
        )

    with col5:
        traffic = st.selectbox(
            "Traffic Source",
            [
                "Email",
                "Organic",
                "Paid Ads",
                "Referral",
                "Social Media"
            ]
        )

    with col6:
        payment = st.selectbox(
            "Payment Method",
            [
                "Cash on Delivery",
                "Credit Card",
                "Debit Card",
                "UPI",
                "Wallet"
            ]
        )

    st.divider()

    # BROWSING BEHAVIOUR

    st.markdown("### 02 / Browsing Behaviour")

    st.caption(
        "Understand the customer's website engagement."
    )

    col7, col8, col9 = st.columns(3)

    with col7:
        session_duration = st.number_input(
            "Session Duration (Minutes)",
            min_value=1.0,
            max_value=227.76,
            value=10.84,
            step=1.0
        )

    with col8:
        pages_viewed = st.number_input(
            "Pages Viewed",
            min_value=1.0,
            max_value=148.07,
            value=7.0,
            step=1.0
        )

    with col9:
        products_viewed = st.number_input(
            "Products Viewed",
            min_value=0,
            max_value=12,
            value=4
        )

    col10, col11 = st.columns(2)

    with col10:
        days_since_visit = st.number_input(
            "Days Since Last Visit",
            min_value=0.0,
            max_value=671.77,
            value=8.47,
            step=1.0
        )

    with col11:
        email_open_rate = st.slider(
            "Email Open Rate",
            min_value=0.0,
            max_value=1.0,
            value=0.50,
            step=0.01
        )

    st.divider()

    # SHOPPING CART INFORMATION

    st.markdown("### 03 / Shopping Cart & Purchase History")

    st.caption(
        "Shopping cart value, discounts and customer history."
    )

    col12, col13, col14 = st.columns(3)

    with col12:
        cart_items = st.number_input(
            "Cart Items",
            min_value=0,
            max_value=7,
            value=1
        )

    with col13:
        cart_value = st.number_input(
            "Cart Value (₹)",
            min_value=14.93,
            max_value=88342.75,
            value=1433.27,
            step=100.0
        )

    with col14:
        discount = st.slider(
            "Discount Percentage",
            min_value=0.14,
            max_value=99.15,
            value=10.82,
            step=0.5
        )

    col15, col16, col17 = st.columns(3)

    with col15:
        previous_orders = st.number_input(
            "Previous Orders",
            min_value=0,
            max_value=15,
            value=3
        )

    with col16:
        customer_rating = st.slider(
            "Customer Rating",
            min_value=1.0,
            max_value=5.0,
            value=3.8,
            step=0.1
        )

    with col17:
        returns = st.number_input(
            "Returns Last Year",
            min_value=0,
            max_value=6,
            value=0
        )

    st.divider()

    submitted = st.form_submit_button(
        "✦  Generate Purchase Prediction",
        use_container_width=True
    )


# =========================================================
# 9. GENERATE PREDICTION
# =========================================================

if submitted:

    input_data = pd.DataFrame([{

        "Age": age,
        "Gender": gender,
        "Device_Type": device,
        "Traffic_Source": traffic,
        "Membership_Type": membership,
        "Payment_Method": payment,
        "Session_Duration_Min": session_duration,
        "Pages_Viewed": pages_viewed,
        "Products_Viewed": products_viewed,
        "Cart_Items": cart_items,
        "Cart_Value_INR": cart_value,
        "Discount_Percent": discount,
        "Previous_Orders": previous_orders,
        "Days_Since_Last_Visit": days_since_visit,
        "Email_Open_Rate": email_open_rate,
        "Customer_Rating": customer_rating,
        "Returns_Last_Year": returns

    }])

    try:

        # Validate and arrange model features

        missing_features = [
            col for col in feature_names
            if col not in input_data.columns
        ]

        if missing_features:
            raise ValueError(
                f"Missing model features: {missing_features}"
            )

        input_data = input_data[feature_names]

        # Generate probability

        purchase_probability = float(
            model.predict_proba(input_data)[0][1]
        )

        # Apply saved threshold

        prediction = int(
            purchase_probability >= threshold
        )

        prediction_label = (
            "Purchase"
            if prediction == 1
            else "No Purchase"
        )

        # Store prediction

        history_record = {

            "Date & Time": datetime.now().strftime(
                "%d-%m-%Y %H:%M:%S"
            ),

            "Age": age,
            "Gender": gender,
            "Membership": membership,
            "Device": device,
            "Cart Value (INR)": cart_value,
            "Session Duration": session_duration,

            "Purchase Probability (%)": round(
                purchase_probability * 100, 2
            ),

            "Prediction": prediction_label

        }

        st.session_state.prediction_history.append(
            history_record
        )

        # Save latest prediction

        st.session_state.last_prediction = {

            "probability": purchase_probability,
            "prediction": prediction,
            "label": prediction_label,

            "timestamp": datetime.now().strftime(
                "%d %b %Y, %I:%M %p"
            )

        }

    except Exception as e:

        st.error(f"Prediction failed: {e}")


# =========================================================
# 10. DISPLAY PREDICTION RESULTS
# =========================================================

result = st.session_state.last_prediction

if result:

    st.divider()

    st.markdown(
        """
        <div class="section-heading">
            Prediction Intelligence
        </div>

        <div class="section-description">
            Model-generated customer purchase probability
            and classification result.
        </div>
        """,
        unsafe_allow_html=True
    )

    probability = result["probability"]

    # Always derive the classification from saved result

    predicted_class = result["prediction"]

    # KPI CARDS

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Purchase Probability",
            f"{probability:.2%}"
        )

    with col2:
        st.metric(
            "No Purchase Probability",
            f"{1 - probability:.2%}"
        )

    with col3:
        st.metric(
            "Decision Threshold",
            f"{threshold:.0%}"
        )

    # GAUGE AND CLASSIFICATION

    gauge_col, result_col = st.columns(
        [1.1, 1],
        gap="large"
    )

    with gauge_col:

        st.markdown("### Purchase Probability")

        gauge = go.Figure(
            go.Indicator(

                mode="gauge+number",

                value=probability * 100,

                number={
                    "suffix": "%",
                    "font": {
                        "size": 48,
                        "color": "#F0F3FA"
                    }
                },

                title={
                    "text": "Likelihood of Purchase",
                    "font": {
                        "size": 15,
                        "color": "#AEBBD4"
                    }
                },

                gauge={

                    "axis": {
                        "range": [0, 100],
                        "tickcolor": "#8997B1"
                    },

                    "bar": {
                        "color": "#8B73FF",
                        "thickness": 0.28
                    },

                    "bgcolor": "#11192C",
                    "borderwidth": 0,

                    "steps": [

                        {
                            "range": [
                                0,
                                threshold * 100
                            ],
                            "color": "#253047"
                        },

                        {
                            "range": [
                                threshold * 100,
                                100
                            ],
                            "color": "#193B42"
                        }

                    ],

                    "threshold": {

                        "line": {
                            "color": "#21C8A4",
                            "width": 4
                        },

                        "thickness": 0.8,
                        "value": threshold * 100

                    }

                }

            )
        )

        gauge.update_layout(
            height=320,
            margin=dict(
                l=25,
                r=25,
                t=65,
                b=20
            ),
            paper_bgcolor="rgba(0,0,0,0)",
            font_color="#F0F3FA"
        )

        st.plotly_chart(
            gauge,
            use_container_width=True,
            config={"displayModeBar": False}
        )

    with result_col:

        st.markdown("### Final Classification")

        if predicted_class == 1:

            result_html = f"""
            <div class="result-card result-success">

                <div class="result-label"
                     style="color:#62DDBA;">
                    MODEL DECISION
                </div>

                <div class="result-title">
                    ✓ Purchase Predicted
                </div>

                <div class="result-description">
                    This customer is classified as likely
                    to make a purchase during the session.
                </div>

                <div class="result-value"
                     style="color:#62DDBA;">
                    {probability:.2%}
                </div>

                <div class="muted-text">
                    Estimated purchase probability
                </div>

            </div>
            """

        else:

            result_html = f"""
            <div class="result-card result-warning">

                <div class="result-label"
                     style="color:#F5BE77;">
                    MODEL DECISION
                </div>

                <div class="result-title">
                    ✕ No Purchase Predicted
                </div>

                <div class="result-description">
                    This customer is classified as unlikely
                    to make a purchase during the session.
                </div>

                <div class="result-value"
                     style="color:#F5BE77;">
                    {probability:.2%}
                </div>

                <div class="muted-text">
                    Estimated purchase probability
                </div>

            </div>
            """

        # Use st.html to render the card, not st.markdown

        st.html(result_html)

        st.caption(
            f"Decision threshold: {threshold:.2%}"
        )

        st.caption(
            f"Prediction generated: {result['timestamp']}"
        )

        st.info(
            "Model predictions are estimates and do not "
            "guarantee actual customer behaviour."
        )


# =========================================================
# 11. PREDICTION HISTORY
# =========================================================

st.divider()

st.markdown(
    """
    <div class="section-heading">
        Prediction History
    </div>

    <div class="section-description">
        Track and review customer predictions generated
        during your current application session.
    </div>
    """,
    unsafe_allow_html=True
)

history = st.session_state.prediction_history

if history:

    history_df = pd.DataFrame(history)

    # HISTORY STATISTICS

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Predictions",
        len(history_df)
    )

    col2.metric(
        "Predicted Purchases",
        int(
            (
                history_df["Prediction"] == "Purchase"
            ).sum()
        )
    )

    col3.metric(
        "Predicted Non-Purchases",
        int(
            (
                history_df["Prediction"] == "No Purchase"
            ).sum()
        )
    )

    st.write("")

    # HISTORY TABLE

    st.dataframe(
        history_df.iloc[::-1],
        use_container_width=True,
        hide_index=True
    )

    # CSV DOWNLOAD

    csv_data = history_df.to_csv(
        index=False
    ).encode("utf-8")

    col_download, col_clear = st.columns([2, 1])

    with col_download:

        st.download_button(
            "↓  Export Prediction History",
            data=csv_data,
            file_name="shopsmart_prediction_history.csv",
            mime="text/csv",
            use_container_width=True
        )

    with col_clear:

        if st.button(
            "Clear History",
            use_container_width=True
        ):

            st.session_state.prediction_history = []
            st.session_state.last_prediction = None

            st.rerun()

else:

    st.info(
        "No prediction records available yet. "
        "Generate your first customer prediction to begin."
    )


# =========================================================
# 12. FOOTER
# =========================================================

st.html("""
<div class="footer">

    <div style="
        display:flex;
        justify-content:space-between;
        flex-wrap:wrap;
        gap:15px;
    ">

        <div>
            <strong style="color:#E4E9F5;">
                ShopSmart
            </strong>
            <br>
            E-Commerce Customer Purchase Prediction
        </div>

        <div style="text-align:right;">
            <strong style="color:#E4E9F5;">
                SAPPHIRE IQ
            </strong>
            <br>
            Machine Learning Project
        </div>

    </div>

    <div style="
        margin-top:20px;
        font-size:11px;
        color:#8997B1;
    ">
        Built with Python, Pandas, Scikit-learn and Streamlit.
        <br>
        Predictions are estimates, not guaranteed outcomes.
    </div>

</div>
""")
