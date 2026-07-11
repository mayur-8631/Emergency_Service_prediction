import streamlit as st
import joblib
import os
from datetime import datetime

# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="Emergency Service Prediction",
    page_icon="🚑",
    layout="wide"
)

# =====================================================
# SIDEBAR
# =====================================================

with st.sidebar:

    st.image(
        "https://img.icons8.com/color/96/ambulance.png",
        width=80
    )

    st.title("Hospital Triage Panel")

    st.markdown("---")

    st.markdown("### Hospital Information")

    st.info("""
🏥 Emergency Service Prediction

🚑 Hospital Triage System

🤖 Random Forest Classifier
""")

    st.markdown("---")

    st.markdown("### Urgency Levels")

    st.error("🔴 High")

    st.warning("🟡 Medium")

    st.success("🟢 Low")

    st.markdown("---")

    st.markdown("### Patient Statistics")

    st.metric("Features Used", "13")

    st.metric("Classes", "3")

    st.metric("Algorithm", "Random Forest")

    st.markdown("---")

    st.caption("Emergency Prediction Dashboard")


st.markdown("""
<style>

/* -----------------------------
   Page Width
------------------------------*/
.block-container{
    padding-top:2rem;
    padding-left:4rem;
    padding-right:4rem;
    padding-bottom:2rem;
}

/* -----------------------------
   Section Headings
------------------------------*/
h1{
    font-size:50px !important;
    font-weight:800 !important;
}

h2{
    font-size:34px !important;
    font-weight:700 !important;
}

h3{
    font-size:28px !important;
    font-weight:700 !important;
}

/* -----------------------------
   Input Labels
------------------------------*/
label{
    font-size:20px !important;
    font-weight:700 !important;
    color:#1E293B !important;
}

/* -----------------------------
   Select Boxes
------------------------------*/
div[data-baseweb="select"]{
    font-size:18px !important;
}

/* -----------------------------
   Number Input
------------------------------*/
input{
    font-size:18px !important;
}

/* -----------------------------
   Slider Text
------------------------------*/
.stSlider{
    font-size:18px !important;
}

/* -----------------------------
   Buttons
------------------------------*/
.stButton > button{
    width:100%;
    height:60px;
    font-size:22px;
    font-weight:bold;
    border-radius:12px;
}

/* -----------------------------
   Thick Borders
------------------------------*/
/* ---------------------------------
   Thick Professional Cards
----------------------------------*/

[data-testid="stVerticalBlockBorderWrapper"]{
    border:4px solid #2563EB !important;
    border-radius:18px !important;
    padding:28px !important;
    margin-bottom:22px !important;
    box-shadow:0 6px 18px rgba(0,0,0,0.12);
    background:white;
}

/* -----------------------------
   Horizontal Divider
------------------------------*/
hr{
    border:2px solid #D1D5DB;
}

/* -----------------------------
   Metric Cards
------------------------------*/
[data-testid="metric-container"]{
    border:2px solid #3B82F6;
    border-radius:12px;
    padding:15px;
}

/* -----------------------------
   Success/Error Boxes
------------------------------*/
[data-testid="stAlert"]{
    border-radius:12px;
    font-size:18px;
}

</style>
""", unsafe_allow_html=True)

# =====================================================
# LOAD MODEL
# =====================================================

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_PATH = os.path.join(BASE_DIR, "models", "random_forest.pkl")

model = joblib.load(MODEL_PATH)

# =====================================================
# DATE & TIME
# =====================================================

current_date = datetime.now().strftime("%d-%m-%Y")
current_time = datetime.now().strftime("%I:%M %p")

# =====================================================
# HEADER
# =====================================================

st.markdown(
    """
    <h1 style='text-align:center;'>
    🚑 Emergency Service Prediction
    </h1>

    <h4 style='text-align:center; color:gray;'>
    AI Powered Hospital Triage System
    </h4>
    """,
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)

with col1:
    st.write(f"**Date :** {current_date}")

with col2:
    st.write(f"**Time :** {current_time}")

st.divider()

# =====================================================
# PATIENT INFORMATION
# =====================================================

with st.container(border=True):

    st.markdown("""
       <h2 style='color:#1565C0; font-size:32px; font-weight:700;'>
       🩺 Patient Information
      </h2>
       """, unsafe_allow_html=True)

    c1, c2 = st.columns(2)

    with c1:

        gender = st.selectbox(
            "Gender",
            ["Male", "Female"]
        )

        age = st.number_input(
            "Age",
            0,
            120,
            30
        )

    with c2:

        arrival = st.selectbox(
            "Arrival Mode",
            [
                "Walking",
                "Public Ambulance",
                "Private Vehicle",
                "Private Ambulance",
                "Other"
            ]
        )

        injury = st.selectbox(
            "Injury",
            ["No", "Yes"]
        )

        mental = st.selectbox(
            "Mental Status",
            [
                "Alert",
                "Verbal Response",
                "Pain Response",
                "Unresponsive"
            ]
        )

        pain = st.selectbox(
            "Pain",
            ["No", "Yes"]
        )

st.divider()

# =====================================================
# VITAL STATISTICS
# =====================================================

with st.container(border=True):

    st.markdown("""
      <h2 style='color:#1565C0; font-size:32px; font-weight:700;'>
      📈 Vital Statistics
      </h2>
      """, unsafe_allow_html=True)

    c1, c2 = st.columns(2)

    with c1:

        sbp = st.number_input(
            "Systolic Blood Pressure (SBP)",
            50,
            250,
            120
        )

        hr = st.number_input(
            "Heart Rate",
            30,
            220,
            80
        )

        bt = st.number_input(
            "Body Temperature (°C)",
            30.0,
            45.0,
            36.5
        )

    with c2:

        dbp = st.number_input(
            "Diastolic Blood Pressure (DBP)",
            30,
            150,
            80
        )

        rr = st.number_input(
            "Respiratory Rate",
            5,
            50,
            18
        )

        spo2 = st.number_input(
            "Oxygen Saturation (%)",
            50,
            100,
            98
        )

    nrs_pain = st.slider(
        "Pain Score (NRS)",
        0,
        10,
        2
    )

st.divider()

predict_btn = st.button(
    "🚑 Predict Urgency",
    use_container_width=True
)

# =====================================================
# ENCODING
# =====================================================

gender_map = {
    "Female": 0,
    "Male": 1
}

arrival_map = {
    "Other": 0,
    "Walking": 1,
    "Public Ambulance": 2,
    "Private Vehicle": 3,
    "Private Ambulance": 4
}

injury_map = {
    "No": 0,
    "Yes": 1
}

mental_map = {
    "Alert": 0,
    "Verbal Response": 1,
    "Pain Response": 2,
    "Unresponsive": 3
}

pain_map = {
    "No": 0,
    "Yes": 1
}

# =====================================================
# PREDICTION
# =====================================================

if predict_btn:

    data = [[
        gender_map[gender],
        age,
        arrival_map[arrival],
        injury_map[injury],
        mental_map[mental],
        pain_map[pain],
        nrs_pain,
        sbp,
        dbp,
        hr,
        rr,
        bt,
        spo2
    ]]

    prediction = int(model.predict(data)[0])

    
    probabilities = model.predict_proba(data)[0]

    confidence = max(probabilities) * 100

    st.divider()

    # =====================================================
    # PREDICTION RESULT
    # =====================================================

    with st.container(border=True):

        st.markdown("""
         <h2 style='color:#1565C0; font-size:32px; font-weight:700;'>
         🚑 Prediction Result
         </h2>
         """, unsafe_allow_html=True)

        if prediction == 0:

            urgency = "HIGH"

            st.error("🔴 HIGH URGENCY")

        elif prediction == 1:

            urgency = "LOW"

            st.success("🟢 LOW URGENCY")

        else:

            urgency = "MEDIUM"

            st.warning("🟡 MEDIUM URGENCY")

        st.write("### Prediction Confidence")

        st.progress(confidence / 100)

        st.metric(
            "Confidence",
            f"{confidence:.2f}%"
        )

    st.divider()

    # =====================================================
    # PATIENT SUMMARY
    # =====================================================

    with st.container(border=True):

        st.markdown("""
         <h2 style='color:#1565C0; font-size:32px; font-weight:700;'>
         📋 Patient Summary
         </h2>
         """, unsafe_allow_html=True)

        col1, col2 = st.columns(2)

        with col1:

            st.write(f"**Gender :** {gender}")
            st.write(f"**Age :** {age} Years")
            st.write(f"**Arrival Mode :** {arrival}")
            st.write(f"**Injury :** {injury}")
            st.write(f"**Mental Status :** {mental}")
            st.write(f"**Pain :** {pain}")

        with col2:

            st.write(f"**SBP :** {sbp} mmHg")
            st.write(f"**DBP :** {dbp} mmHg")
            st.write(f"**Heart Rate :** {hr} bpm")
            st.write(f"**Respiratory Rate :** {rr} bpm")
            st.write(f"**Temperature :** {bt} °C")
            st.write(f"**SpO₂ :** {spo2}%")
            st.write(f"**Pain Score :** {nrs_pain}/10")


    st.divider()

    # =====================================================
    # MEDICAL RECOMMENDATIONS
    # =====================================================

    with st.container(border=True):

        st.markdown("""
           <h2 style='color:#1565C0; font-size:32px; font-weight:700;'>
          💊 Medical Recommendations
           </h2>
           """, unsafe_allow_html=True)

        if urgency == "HIGH":

            col1, col2 = st.columns(2)

            with col1:

                st.markdown("### 💉 Prescription")

                st.write("""
• Immediate Emergency Physician Consultation

• Oxygen Support (if SpO₂ < 94%)

• IV Fluids

• ECG Monitoring

• Pain Management

• Continuous Vital Monitoring
""")

            with col2:

                st.markdown("### ⚠️ Precautions")

                st.write("""
• Shift patient to Emergency Department

• Monitor BP, HR and SpO₂ every 5 minutes

• Do not leave patient unattended

• Prepare emergency equipment

• Keep patient under continuous observation
""")

        elif urgency == "MEDIUM":

            col1, col2 = st.columns(2)

            with col1:

                st.markdown("### 💉 Prescription")

                st.write("""
• Doctor Consultation

• Symptomatic Treatment

• Pain Medication if Required

• Observe Patient

• Repeat Vital Assessment
""")

            with col2:

                st.markdown("### ⚠️ Precautions")

                st.write("""
• Monitor Vital Signs

• Reassess every 30 minutes

• Observe symptom progression

• Escalate if condition worsens

• Encourage adequate hydration
""")

        else:

            col1, col2 = st.columns(2)

            with col1:

                st.markdown("### 💉 Prescription")

                st.write("""
• Routine Consultation

• Basic Medication

• Adequate Hydration

• Home Care Instructions

• Follow-up if required
""")

            with col2:

                st.markdown("### ⚠️ Precautions")

                st.write("""
• Take adequate rest

• Drink plenty of fluids

• Continue prescribed medication

• Monitor symptoms

• Visit hospital if symptoms worsen
""")

    st.divider()

    # =====================================================
    # MODEL INFORMATION
    # =====================================================

    with st.container(border=True):

        st.markdown("""
          <h2 style='color:#1565C0; font-size:32px; font-weight:700;'>
          📊 Model Information
          </h2>
          """, unsafe_allow_html=True)
        c1, c2, c3, c4 = st.columns(4)

        with c1:
            st.metric(
                "Algorithm",
                "Random Forest"
            )

        with c2:
            st.metric(
                "Training Accuracy",
                "91.8%"
            )

        with c3:
            st.metric(
                "Confidence",
                f"{confidence:.2f}%"
            )

        with c4:
            st.metric(
                "Features",
                "13"
            )

        st.info(
            "Prediction is generated using patient demographics, arrival mode, mental status and vital statistics."
        )

# =====================================================
# FOOTER
# =====================================================

st.divider()

st.caption(
    "Emergency Service Prediction • AI Powered Hospital Triage System"
)

