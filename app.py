import streamlit as st

from agents.prediction_agent import predict_stress
from agents.shap_agent import explain_prediction
from agents.report_agent import generate_report

# -------------------------
# Page Config
# -------------------------
st.set_page_config(
    page_title="AI Health Monitoring System",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# -------------------------
# Custom CSS
# -------------------------
st.markdown("""
<style>

#MainMenu{visibility:hidden;}
footer{visibility:hidden;}
header{visibility:hidden;}

.stApp{
    background:#0F172A;
}

.block-container{
    max-width:1350px;
    padding-top:2rem;
    padding-bottom:2rem;
}

.title{
    font-size:44px;
    font-weight:800;
    color:#F8FAFC;
}

.subtitle{
    color:#CBD5E1;
    font-size:18px;
    margin-bottom:25px;
}

div[data-testid="stVerticalBlock"]>div:has(>div[data-testid="stVerticalBlockBorderWrapper"]){
    background:#1E293B;
    border-radius:18px;
    padding:28px;
}

.stButton > button{
    width:100%;
    height:68px;
    border:none;
    border-radius:16px;
    font-size:67px;
    font-weight:700;
    color:white;
    background:linear-gradient(135deg,#2563EB,#3B82F6);
    box-shadow:0 8px 25px rgba(37,99,235,.35);
    transition:all .25s ease;
}

.stButton > button:hover{
    transform:translateY(-2px);
    box-shadow:0 12px 30px rgba(37,99,235,.45);
}
            
div[data-baseweb="input"] input{
    font-size:22px !important;
    height:62px !important;
}

div[data-testid="stWidgetLabel"] p{
    font-size:18px !important;
    font-weight:700 !important;
    color:white !important;
}
.stProgress > div > div > div > div{
    height:14px;
    border-radius:20px;
}

</style>
""", unsafe_allow_html=True)

# -------------------------
# Header
# -------------------------

st.markdown('<div class="title">🩺 AI Health Monitoring System</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="subtitle">Predict stress levels using physiological parameters powered by Artificial Intelligence.</div>',
    unsafe_allow_html=True
)

left, right = st.columns([1.35, 0.95], gap="large")

# ============================================================
# LEFT COLUMN
# ============================================================

with left:

    with st.container(border=True):

        st.markdown("""
            <h2 style="
            font-size:36px;
            font-weight:700;
            margin-bottom:20px;">
            👤 Patient Vitals
            </h2>
            """, unsafe_allow_html=True)

        heart_rate = st.number_input(
            "❤️ Heart Rate (bpm)",
            min_value=40,
            max_value=180,
            value=80
        )
        st.caption("Normal range: 60–100 bpm")

        temperature = st.number_input(
            "🌡 Body Temperature (°C)",
            min_value=35.0,
            max_value=42.0,
            value=37.0,
            step=0.1
        )
        st.markdown(
            "<p style='color:#94A3B8;font-size:16px;margin-top:-8px;'>Normal range: 60–100 bpm</p>",
            unsafe_allow_html=True
        )

        respiration = st.number_input(
            "🫁 Respiration Rate",
            min_value=8,
            max_value=40,
            value=18
        )
        st.caption("Normal range: 12–20 breaths/min")

        predict = st.button(
            "🩺 Predict Stress",
            use_container_width=True
        )

# ============================================================
# RIGHT COLUMN
# ============================================================

with right:

    with st.container(border=True):

        st.markdown("""
        <h2 style="
        font-size:36px;
        font-weight:700;
        margin-bottom:30px;">
        📊 AI Prediction
        </h2>
        """, unsafe_allow_html=True)

        if not predict:

            st.info("Click **Analyze Patient** to generate the AI health report.")

        else:

            with st.spinner("Analyzing Patient..."):

                prediction = predict_stress(
                    heart_rate,
                    temperature,
                    respiration
                )

            stress_level = prediction["stress_level"]

            # -----------------------------------
            # Prediction Colors
            # -----------------------------------

            # Colors
            if stress_level.lower() == "low":
                color = "#22C55E"
                icon = "🟢"
                subtitle = "Healthy Condition"

            elif stress_level.lower() == "medium":
                color = "#F59E0B"
                icon = "🟡"
                subtitle = "Moderate Stress"

            else:
                color = "#EF4444"
                icon = "🔴"
                subtitle = "High Stress"

            # Status calculation
            hr_status = (
                "Low" if heart_rate < 60 else
                "Normal" if heart_rate <= 100 else
                "Elevated"
            )

            temp_status = (
                "Low" if temperature < 36.5 else
                "Normal" if temperature <= 37.5 else
                "Elevated"
            )

            resp_status = (
                "Low" if respiration < 12 else
                "Normal" if respiration <= 20 else
                "Elevated"
            )

            # Prediction
            col_icon, col_text = st.columns([1, 4])

            with col_icon:
                st.markdown(
                    f"<h1 style='text-align:center;'>{icon}</h1>",
                    unsafe_allow_html=True
                )

            with col_text:
                st.markdown(
                    f"""
                    <h1 style="color:{color};margin-bottom:0;">
                    {stress_level.upper()}
                    </h1>

                    <p style="font-size:20px;color:#CBD5E1;">
                    {subtitle}
                    </p>
                    """,
                    unsafe_allow_html=True
                )

            st.divider()

            st.subheader("🩺 Health Status")

            st.markdown(
                f"""
                **Stress Level :**
                <span style="color:{color};font-weight:700;">
                {stress_level.upper()}
                </span>
                """,
                unsafe_allow_html=True,
            )

            st.markdown(
                f"❤️ **Heart Rate :** {heart_rate} bpm ({hr_status})"
            )

            st.markdown(
                f"🌡 **Temperature :** {temperature:.1f} °C ({temp_status})"
            )

            st.markdown(
                f"🫁 **Respiration :** {respiration} breaths/min ({resp_status})"
            )
            st.markdown("<br>", unsafe_allow_html=True)

# ============================================================
# AI REPORT
# ============================================================

if predict:

    # ---------------------------------------
    # SHAP Explanation
    # ---------------------------------------
    shap_result = explain_prediction(
        heart_rate,
        temperature,
        respiration
    )

    # ---------------------------------------
    # Generate AI Report
    # ---------------------------------------
    report = generate_report(
        prediction,
        shap_result
    )

    import re

    # ---------------------------------------
    # Extract AI Insights
    # ---------------------------------------
    insights = []

    main_reason = re.search(
        r"Main Reason:(.*?)Recommendations:",
        report,
        re.DOTALL
    )

    if main_reason:

        reason_text = main_reason.group(1)

        insights = [
            item.strip()
            for item in reason_text.split("•")
            if item.strip()
        ]

    # ---------------------------------------
    # Extract Recommendations
    # ---------------------------------------
    recommendations = []

    recommendation = re.search(
        r"Recommendations:(.*?)Medical Note:",
        report,
        re.DOTALL
    )

    if recommendation:

        recommendation_text = recommendation.group(1)

        recommendations = [
            item.strip()
            for item in recommendation_text.split("•")
            if item.strip()
        ]

    # ---------------------------------------
    # Extract Medical Note
    # ---------------------------------------
    medical_note = ""

    note = re.search(
        r"Medical Note:(.*)",
        report,
        re.DOTALL
    )

    if note:

        medical_note = (
            note.group(1)
            .replace("•", "")
            .strip()
        )

    # ============================================================
    # AI INSIGHTS
    # ============================================================

    st.markdown("---")

    st.markdown("""
    <h2 style="
    font-size:30px;
    font-weight:700;
    margin-bottom:20px;">
    🧠 AI Insights
    </h2>
    """, unsafe_allow_html=True)

    for item in insights:

        st.markdown(
            f"""
            <div style="
            background:#1E293B;
            padding:16px;
            border-left:5px solid #22C55E;
            border-radius:12px;
            margin-bottom:12px;
            font-size:18px;
            ">
            ✅ {item}
            </div>
            """,
            unsafe_allow_html=True
        )

    # ============================================================
    # AI RECOMMENDATIONS
    # ============================================================

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("""
    <h2 style="
    font-size:30px;
    font-weight:700;
    margin-bottom:20px;">
    🤖 AI Recommendations
    </h2>
    """, unsafe_allow_html=True)

    for item in recommendations:

        st.markdown(
            f"""
            <div style="
            background:#1E293B;
            padding:16px;
            border-left:5px solid #3B82F6;
            border-radius:12px;
            margin-bottom:12px;
            font-size:18px;
            ">
            💡 {item}
            </div>
            """,
            unsafe_allow_html=True
        )

    # ============================================================
    # Medical Disclaimer
    # ============================================================

    st.markdown("<br>", unsafe_allow_html=True)

    st.info(medical_note)