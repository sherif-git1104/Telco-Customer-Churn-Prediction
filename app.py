import streamlit as st
import json
import pandas as pd
from pathlib import Path
from catboost import CatBoostClassifier

st.set_page_config(
    page_title="ChurnIQ | Customer Retention",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed"
)

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "Models" / "catboost_churn_model.cbm"
FEATURES_PATH = BASE_DIR / "Models" / "selected_features.json"


@st.cache_resource
def load_model():
    model = CatBoostClassifier()
    model.load_model(str(MODEL_PATH))
    return model


@st.cache_data
def load_selected_features():
    with FEATURES_PATH.open("r", encoding="utf-8") as file:
        return json.load(file)


try:
    model = load_model()
    selected_features = load_selected_features()
except (FileNotFoundError, OSError, ValueError) as error:
    st.error(f"Unable to initialize the app: {error}")
    st.stop()

st.markdown(
    """
    <style>
    :root {
        --ink: #14213d;
        --muted: #68768d;
        --teal: #0e9f91;
        --line: #e5ebf3;
        --surface: #ffffff;
    }

    .stApp {
        background:
            radial-gradient(ellipse at 12% 0%, rgba(14, 159, 145, 0.09), transparent 31%),
            #f5f7fb;
        color: var(--ink);
        font-family: Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    }

    [data-testid="stHeader"] { background: transparent; }
    [data-testid="stMainBlockContainer"] {
        max-width: 1240px;
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    h1, h2, h3 {
        color: var(--ink);
        font-family: Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
        letter-spacing: -0.035em;
    }

    .hero {
        position: relative;
        overflow: hidden;
        padding: 2.5rem 2.75rem;
        margin-bottom: 1.4rem;
        border: 1px solid rgba(255, 255, 255, 0.12);
        border-radius: 24px;
        color: #fff;
        background: linear-gradient(118deg, #14213d 0%, #1e3659 58%, #146b70 100%);
        box-shadow: 0 18px 45px rgba(20, 33, 61, 0.16);
    }

    .hero:after {
        content: "";
        position: absolute;
        width: 290px;
        height: 290px;
        top: -150px;
        right: 6%;
        border: 1px solid rgba(255,255,255,0.12);
        border-radius: 50%;
        box-shadow: 0 0 0 34px rgba(255,255,255,0.035), 0 0 0 70px rgba(255,255,255,0.025);
    }

    .eyebrow {
        margin-bottom: 0.65rem;
        color: #9ce8dc;
        font-size: 0.76rem;
        font-weight: 700;
        letter-spacing: 0.16em;
        text-transform: uppercase;
    }

    .hero h1 {
        margin: 0;
        color: #fff;
        font-size: clamp(2rem, 4vw, 3.1rem);
        line-height: 1.12;
    }

    .hero-copy {
        max-width: 650px;
        margin-top: 0.85rem;
        color: #d3deec;
        font-size: 1.02rem;
        line-height: 1.65;
    }

    .status-pill {
        display: inline-flex;
        align-items: center;
        gap: 0.5rem;
        margin-top: 1.25rem;
        padding: 0.48rem 0.8rem;
        border: 1px solid rgba(194, 247, 229, 0.24);
        border-radius: 99px;
        color: #d3f8ed;
        background: rgba(255,255,255,0.08);
        font-size: 0.8rem;
        font-weight: 600;
    }

    .section-heading {
        margin: 1.55rem 0 0.2rem;
        color: var(--ink);
        font-family: Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
        font-size: 1.28rem;
        font-weight: 800;
        letter-spacing: -0.025em;
    }

    .section-copy {
        margin-bottom: 1rem;
        color: var(--muted);
        font-size: 0.92rem;
    }

    .st-key-personal-details,
    .st-key-services,
    .st-key-plan-billing {
        border: 1px solid var(--line);
        border-radius: 18px;
        background: var(--surface);
        box-shadow: 0 8px 25px rgba(20, 33, 61, 0.045);
    }

    .st-key-personal-details h4,
    .st-key-services h4,
    .st-key-plan-billing h4 {
        margin: 0 0 1rem;
        color: #20324d;
        font-size: 1rem;
        font-weight: 700;
        letter-spacing: -0.015em;
    }

    [data-testid="stWidgetLabel"] p {
        color: #394860;
        font-size: 0.86rem;
        font-weight: 600;
    }

    [data-baseweb="select"] > div, [data-baseweb="input"] > div {
        border-color: #dce4ee;
        border-radius: 10px;
        background: #fbfcfe;
    }

    [data-baseweb="select"] div {
        color: var(--ink) !important;
    }

    [data-testid="stNumberInput"] input {
        color: var(--ink) !important;
        background: #fbfcfe !important;
    }

    [data-baseweb="select"] > div:hover, [data-baseweb="input"] > div:hover {
        border-color: #8acfc4;
    }

    [data-testid="stNumberInput"] button {
        color: #317b77 !important;
        border-color: #dce4ee !important;
        background: #f5f8fb !important;
    }

    [data-testid="stNumberInput"] button:hover {
        color: #126b5e !important;
        background: #e8f5f2 !important;
    }

    [data-testid="stButton"] > button {
        min-height: 3.1rem;
        padding: 0 1.7rem;
        border: 0;
        border-radius: 11px;
        color: #fff;
        background: linear-gradient(100deg, #087f78, #0e9f91);
        box-shadow: 0 8px 18px rgba(14, 159, 145, 0.22);
        font-size: 0.98rem;
        font-weight: 700;
        transition: transform 150ms ease, box-shadow 150ms ease;
    }

    [data-testid="stButton"] > button:hover {
        border: 0;
        color: #fff;
        box-shadow: 0 11px 24px rgba(14, 159, 145, 0.3);
        transform: translateY(-1px);
    }

    .result-card {
        margin: 0.6rem 0 1rem;
        padding: 1.35rem 1.5rem;
        border: 1px solid #ccebe2;
        border-radius: 16px;
        background: linear-gradient(105deg, #effbf7, #f7fcfa);
    }

    .result-card.risk {
        border-color: #f2d6bb;
        background: linear-gradient(105deg, #fff7ed, #fffaf5);
    }

    .result-label {
        margin-bottom: 0.35rem;
        color: #54716d;
        font-size: 0.76rem;
        font-weight: 700;
        letter-spacing: 0.12em;
        text-transform: uppercase;
    }

    .result-card.risk .result-label { color: #9b6336; }
    .result-title {
        color: #126b5e;
        font-family: Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
        font-size: 1.3rem;
        font-weight: 800;
    }

    .result-card.risk .result-title { color: #a4551d; }
    .result-copy { margin-top: 0.35rem; color: #62766f; font-size: 0.9rem; }
    div[data-testid="stMetric"] {
        padding: 1rem 1.1rem;
        border: 1px solid var(--line);
        border-radius: 14px;
        background: #fff;
    }

    div[data-testid="stMetricLabel"] { color: var(--muted); }
    div[data-testid="stMetricValue"] {
        color: var(--ink);
        font-family: Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    }

    .footer-note {
        margin-top: 2rem;
        padding-top: 1rem;
        border-top: 1px solid var(--line);
        color: #8490a2;
        font-size: 0.78rem;
        text-align: center;
    }

    @media (max-width: 700px) {
        [data-testid="stMainBlockContainer"] { padding: 1rem 1rem 2rem; }
        .hero { padding: 1.8rem 1.4rem; border-radius: 18px; }
    }
    </style>
    """,
    unsafe_allow_html=True
)

st.markdown(
    """
    <section class="hero">
        <div class="eyebrow">Customer intelligence · Retention analytics</div>
        <h1>See churn before it happens.</h1>
        <div class="hero-copy">
            Understand a customer's likelihood to leave with a clear, data-driven
            prediction. Enter their profile below to get started.
        </div>
        <div class="status-pill">● &nbsp; Prediction engine ready</div>
    </section>
    """,
    unsafe_allow_html=True
)

overview = st.columns(3)
overview[0].metric("Model", "CatBoost", help="The trained model powering this prediction.")
overview[1].metric("Input signals", f"{len(selected_features)}", help="Selected customer features used by the model.")
overview[2].metric("Built for", "Retention", help="Turn customer signals into retention insights.")

st.markdown('<div class="section-heading">Customer profile</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="section-copy">A few details help create a more relevant prediction.</div>',
    unsafe_allow_html=True
)

profile_column, services_column = st.columns([0.92, 1.08], gap="large")

with profile_column:
    with st.container(border=True, key="personal-details"):
        st.markdown("#### Personal details")
        gender = st.selectbox("Gender", ["Male", "Female"])
        senior_citizen = st.selectbox("Senior Citizen", ["No", "Yes"])
        partner = st.selectbox("Does the customer have a partner?", ["Yes", "No"])
        dependents = st.selectbox("Does the customer have dependents?", ["Yes", "No"])
        tenure = st.number_input(
            "Tenure (Months)",
            min_value=0,
            max_value=72,
            value=12,
            step=1
        )

with services_column:
    with st.container(border=True, key="services"):
        st.markdown("#### Services")
        service_left, service_right = st.columns(2, gap="medium")
        with service_left:
            phone_service = st.selectbox("Phone Service", ["Yes", "No"])
            internet_service = st.selectbox("Internet Service", ["DSL", "Fiber optic", "No"])
            online_backup = st.selectbox(
                "Online Backup",
                ["Yes", "No", "No internet service"]
            )
            tech_support = st.selectbox(
                "Tech Support",
                ["Yes", "No", "No internet service"]
            )
            streaming_movies = st.selectbox(
                "Streaming Movies",
                ["Yes", "No", "No internet service"]
            )
        with service_right:
            multiple_lines = st.selectbox(
                "Multiple Lines",
                ["No", "Yes", "No phone service"]
            )
            online_security = st.selectbox(
                "Online Security",
                ["Yes", "No", "No internet service"]
            )
            device_protection = st.selectbox(
                "Device Protection",
                ["Yes", "No", "No internet service"]
            )
            streaming_tv = st.selectbox(
                "Streaming TV",
                ["Yes", "No", "No internet service"]
            )

with st.container(border=True, key="plan-billing"):
    st.markdown("#### Plan & billing")
    billing_plan, billing_payment, billing_paperless = st.columns(3, gap="medium")
    with billing_plan:
        contract = st.selectbox(
            "Contract",
            ["Month-to-month", "One year", "Two year"]
        )
    with billing_payment:
        payment_method = st.selectbox(
            "Payment Method",
            [
                "Electronic check",
                "Mailed check",
                "Bank transfer (automatic)",
                "Credit card (automatic)"
            ]
        )
    with billing_paperless:
        paperless_billing = st.selectbox("Paperless Billing", ["Yes", "No"])

    charge_monthly, charge_total = st.columns(2, gap="medium")
    with charge_monthly:
        monthly_charges = st.number_input(
            "Monthly Charges",
            min_value=0.0,
            value=70.0,
            step=1.0
        )
    with charge_total:
        total_charges = st.number_input(
            "Total Charges",
            min_value=0.0,
            value=840.0,
            step=10.0
        )

st.markdown("")
_, button_center, _ = st.columns([1, 1.5, 1])
with button_center:
    predict_clicked = st.button(
        "✦  Analyze churn risk",
        use_container_width=True
    )

if predict_clicked:
    customer_data = {
        "gender": gender,
        "SeniorCitizen": senior_citizen,
        "Partner": partner,
        "Dependents": dependents,
        "tenure": tenure,
        "PhoneService": phone_service,
        "MultipleLines": multiple_lines,
        "InternetService": internet_service,
        "OnlineSecurity": online_security,
        "OnlineBackup": online_backup,
        "DeviceProtection": device_protection,
        "TechSupport": tech_support,
        "StreamingTV": streaming_tv,
        "StreamingMovies": streaming_movies,
        "Contract": contract,
        "PaperlessBilling": paperless_billing,
        "PaymentMethod": payment_method,
        "MonthlyCharges": monthly_charges,
        "TotalCharges": total_charges
    }

    customer_df = pd.DataFrame([customer_data])

    # Calculate AdditionalServiceCount
    service_columns = [
        "OnlineSecurity",
        "OnlineBackup",
        "DeviceProtection",
        "TechSupport",
        "StreamingTV",
        "StreamingMovies"
    ]

    customer_df["AdditionalServiceCount"] = (
        customer_df[service_columns] == "Yes"
    ).sum(axis=1)

    # Binary Encoding
    customer_df["gender"] = customer_df["gender"].map({
        "Female": 0,
        "Male": 1
    })

    binary_columns = [
        "SeniorCitizen",
        "Partner",
        "Dependents",
        "PhoneService",
        "PaperlessBilling"
    ]

    for column in binary_columns:
        customer_df[column] = customer_df[column].map({
            "No": 0,
            "Yes": 1
        })

    # One-Hot Encoding

    categorical_columns = [
        "MultipleLines",
        "InternetService",
        "OnlineSecurity",
        "OnlineBackup",
        "DeviceProtection",
        "TechSupport",
        "StreamingTV",
        "StreamingMovies",
        "Contract",
        "PaymentMethod"
    ]

    customer_df = pd.get_dummies(
        customer_df,
        columns=categorical_columns,
        dtype=int
    )

    # Align customer data with model features
    customer_df = customer_df.reindex(
        columns=selected_features,
        fill_value=0
    )

    # Generate prediction
    prediction = model.predict(customer_df)

    # Calculate prediction probabilities
    probability = model.predict_proba(customer_df)

    # Extract churn prediction
    churn_prediction = prediction[0]

    # Extract churn probability
    churn_probability = probability[0][1] * 100

    if churn_prediction == 1:
        st.markdown(
            """
            <div class="result-card risk">
                <div class="result-label">Prediction outcome</div>
                <div class="result-title">Elevated churn risk</div>
                <div class="result-copy">This customer may be likely to leave. Consider a timely retention check-in.</div>
            </div>
            """,
            unsafe_allow_html=True
        )
    else:
        st.markdown(
            """
            <div class="result-card">
                <div class="result-label">Prediction outcome</div>
                <div class="result-title">Low churn risk</div>
                <div class="result-copy">This customer is less likely to leave based on the information provided.</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    result_metric, result_context = st.columns([1, 2])
    with result_metric:
        st.metric(
            label="Estimated churn likelihood",
            value=f"{churn_probability:.2f}%"
        )
    with result_context:
        st.markdown("#### Probability overview")
        st.progress(float(churn_probability / 100))

st.markdown(
    '<div class="footer-note">Customer Churn Prediction · Machine learning insights for better customer experiences</div>',
    unsafe_allow_html=True
)


