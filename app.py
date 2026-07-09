import streamlit as st

from agents.prediction_agent import predict_stress
from agents.shap_agent import explain_prediction
from agents.report_agent import generate_report

st.set_page_config(
    page_title="AI Health Monitoring System",
    page_icon="🩺",
    layout="centered"
)
st.markdown("""
<style>

/* Increase label size */
div[data-testid="stNumberInput"] label p{
    font-size:22px !important;
    font-weight:600 !important;
}

/* Increase input text size */
div[data-testid="stNumberInput"] input{
    font-size:20px !important;
    font-weight:500 !important;
}

/* Increase +/- button size */
button[kind="secondary"]{
    font-size:18px !important;
}

</style>
""", unsafe_allow_html=True)
st.markdown("""
<style>
[data-testid="stButton"] button p {
    font-size: 22px !important;
    font-weight: 700 !important;
}

[data-testid="stButton"] button {
    height: 60px !important;
    border-radius: 12px !important;
}
</style>
""", unsafe_allow_html=True)

st.title("🩺 AI Health Monitoring System")

st.markdown(
    "Predict stress level using physiological parameters."
)

st.divider()

heart_rate = st.number_input(
    "**❤️ Heart Rate (bpm)**",
    min_value=40,
    max_value=180,
    value=80
)
st.markdown(
    "<span style='color:gray; font-size:15px;'>Range: 40–180 bpm</span>",
    unsafe_allow_html=True
)

temperature = st.number_input(
    "**🌡 Temperature (°C)**",
    min_value=35.0,
    max_value=42.0,
    value=37.0,
    step=0.1
)
st.markdown(
    "<span style='color:gray; font-size:15px;'>Range: 35.0–42.0 °C</span>",
    unsafe_allow_html=True
)


respiration = st.number_input(
    "**🫁 Respiration Rate**",
    min_value=8,
    max_value=40,
    value=18
)
st.markdown(
    "<span style='color:gray; font-size:15px;'>Range:8–40 breaths/min</span>",
    unsafe_allow_html=True
)


predict_button = st.button(f"**🔍 Predict Stress**")

if predict_button:

    # Prediction
    prediction = predict_stress(
        heart_rate,
        temperature,
        respiration
    )

    # SHAP Explanation
    shap_result = explain_prediction(
        heart_rate,
        temperature,
        respiration
    )

    # AI Report
    report = generate_report(
        prediction,
        shap_result
    )

    # ============================
    # Prediction Result
    # ============================

    stress_level = prediction["stress_level"]

    if stress_level == "Low":
        color = "#d4edda"
        border = "#5fab70"
        icon = "🟢"

    elif stress_level == "Medium":
        color = "#fff3cd"
        border = "#c1ae74"
        icon = "🟡"

    else:
        color = "#f8d7da"
        border = "#9c3c45"
        icon = "🔴"

    st.markdown(
        f"""
        <div style="
            background-color:{color};
            border-left:8px solid {border};
            padding:10px;
            border-radius:12px;
            margin-bottom:20px;
        ">
            <span style="
                font-size:23px;
                font-weight:700;
            ">
                {icon} Stress Level: {stress_level}
            </span>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.metric(
        label="**Prediction Confidence**",
        value=f"{prediction['confidence']}%"
    )

    st.divider()


    # ============================
    # AI Recommendation
    # ============================

    st.subheader("💡 AI Recommendation")

    lines = report.split("\n")

    current_section = ""

    for line in lines:

        line = line.strip()

        if not line:
            continue

        if line.startswith("Stress Level"):
            continue

        elif line.startswith("Main Reason"):
            current_section = "reason"
            st.markdown("### 🧠 Main Reason")

        elif line.startswith("Recommendations"):
            current_section = "recommendation"
            st.markdown("### 💡 Recommendations")

        elif line.startswith("Medical Note"):
            current_section = "note"
            st.markdown("### ⚠️ Medical Note")

        elif line.startswith("•"):

            if current_section == "reason":
                st.markdown(
                    f"""
                    <p style="font-size:20px; margin-bottom:12px;">
                    • {line[1:].strip()}
                    </p>
                    """,
                    unsafe_allow_html=True
                )

            elif current_section == "recommendation":
                st.markdown(
                f"""
                <p style="font-size:20px; margin-bottom:12px;">
                • {line[1:].strip()}
                </p>
                """,
                unsafe_allow_html=True
            )

            elif current_section == "note":
                    st.markdown(
                    f"""
                    <p style="font-size:20px; margin-bottom:12px;">
                    • {line[1:].strip()}
                    </p>
                    """,
                    unsafe_allow_html=True
                )

    st.divider()