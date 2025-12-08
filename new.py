# ===============================================
# 💓 HEART DIISEASE TYPE PREDICTOR
# FINAL YEAR PROJECT – STREAMLIT APP
# WITH PROFESSIONAL PDF REPORT DOWNLOAD
# ===============================================

import streamlit as st
import pandas as pd
import joblib
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from datetime import datetime

# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(
    page_title="Heart Disease Diagnosis",
    page_icon="💓",
    layout="centered"
)

# -----------------------------
# LOAD MODEL & SCALER
# -----------------------------
model = joblib.load("heart_model.pkl")
scaler = joblib.load("scaler.pkl")

# -----------------------------
# DISEASE MAP
# -----------------------------
disease_map = {
    0: "✅ No Disease",
    1: "🫀 Angina",
    2: "🩺 Coronary Artery Disease",
    3: "🚑 Myocardial Infarction",
    4: "⚠️ Heart Failure"
}

# -----------------------------
# PRECAUTIONS MAP
# -----------------------------
precautions = {
    0: ["Balanced diet", "30 min daily exercise", "Avoid smoking & alcohol", "Regular checkups"],
    1: ["Avoid heavy activity", "Stress control", "Low salt diet", "Follow medication"],
    2: ["Quit smoking", "Low fat diet", "Monitor BP & cholesterol", "Cardiology visits"],
    3: ["Post-attack medicines", "Cardiac rehab", "Avoid stress", "Medical supervision"],
    4: ["Limit salt & fluids", "Daily weight monitoring", "Low exertion", "Heart checkups"]
}

# ==========================================================
# HOSPITAL STYLE PDF FUNCTION
# ==========================================================
def create_pdf(patient_name, df, disease, precautions_list):

    filename = "Heart_Disease_Report.pdf"
    c = canvas.Canvas(filename, pagesize=A4)
    w, h = A4

    # ================= HEADER =================
    c.setFont("Helvetica-Bold", 18)
    c.drawCentredString(w/2, h-45, "CITY HEART CARE DIAGNOSTIC CENTER")

    c.setFont("Helvetica", 11)
    c.drawCentredString(w/2, h-65, "AI Powered Cardiac Diagnosis Report")
    c.line(40, h-75, w-40, h-75)

    # ================= PATIENT INFO =================
    c.setFont("Helvetica-Bold", 11)
    c.drawString(40, h-100, f"Patient Name : {patient_name}")

    # ================= PATIENT DATA =================
    y = h-130

    c.setFont("Helvetica-Bold", 13)
    c.drawString(40, y, "PATIENT CLINICAL PARAMETERS")
    y -= 12
    c.line(40, y, w-40, y)
    y -= 20

    c.setFont("Helvetica", 10)

    row = df.iloc[0]

    values = [
        ("Age", row["age"]),
        ("Sex", "Male" if row["sex"] == 1 else "Female"),
        ("Chest Pain Type", row["cp"]),
        ("Blood Pressure", row["trestbps"]),
        ("Cholesterol", row["chol"]),
        ("Fasting Blood Sugar", row["fbs"]),
        ("ECG Result", row["restecg"]),
        ("Max Heart Rate", row["thalach"]),
        ("Exercise Angina", row["exang"]),
        ("Oldpeak", row["oldpeak"]),
        ("Slope", row["slope"]),
        ("Major Vessels", row["ca"]),
        ("Thalassemia", row["thal"]),
    ]

    for i in range(0, len(values), 2):
        left = values[i]
        right = values[i+1] if i+1 < len(values) else None

        c.drawString(40, y, f"{left[0]} : {left[1]}")
        if right:
            c.drawString(w/2+20, y, f"{right[0]} : {right[1]}")
        y -= 18

    # ================= DIAGNOSIS =================
    y -= 25
    c.setFont("Helvetica-Bold", 14)
    c.drawString(40, y, "FINAL DIAGNOSIS")
    y -= 10
    c.line(40, y, w-40, y)
    y -= 20

    c.setFont("Helvetica-Bold", 16)
    c.setFillColorRGB(0.8, 0, 0)
    c.drawString(40, y, disease)
    c.setFillColorRGB(0, 0, 0)

    # ================= PRECAUTIONS =================
    y -= 35
    c.setFont("Helvetica-Bold", 12)
    c.drawString(40, y, "MEDICAL PRECAUTIONS")
    y -= 10
    c.line(40, y, w-40, y)
    y -= 18

    c.setFont("Helvetica", 10)
    for p in precautions_list:
        c.drawString(50, y, f"• {p}")
        y -= 15

    # ================= FOOTER =================
    y -= 15
    c.line(40, y, w-40, y)
    y -= 18

    c.setFont("Helvetica", 9)
    c.drawCentredString(
        w/2,
        y,
        f"Report Generated on: {datetime.now().strftime('%d-%m-%Y %I:%M %p')}"
    )

    c.save()
    return filename

# ==========================================================
# CUSTOM UI
# ==========================================================
st.markdown("""
<style>
.main {background:#f8fbff;}
.card {
    padding:25px;
    box-shadow:0px 0px 12px #ccc;
    border-radius:12px;
    background:white;
}
</style>
""", unsafe_allow_html=True)

st.markdown("<h1 style='text-align:center;color:#b71c1c'>💓 HEART DISEASE PREDICTION SYSTEM</h1>", unsafe_allow_html=True)
st.markdown("<h4 style='text-align:center;'>AI Powered Medical Diagnosis</h4>", unsafe_allow_html=True)
st.divider()

# ================= INPUT FORM =================
st.markdown("<div class='card'>", unsafe_allow_html=True)

patient_name = st.text_input("👤 Patient Full Name")

c1, c2 = st.columns(2)

with c1:
    age = st.number_input("Age", 1, 100, 45)
    sex = st.selectbox("Sex (0=Female,1=Male)", [0,1])
    cp = st.selectbox("Chest Pain Type", [0,1,2,3])
    trestbps = st.number_input("Blood Pressure", 80, 200, 120)
    chol = st.number_input("Cholesterol", 100, 500, 200)
    fbs = st.selectbox("Fasting Blood Sugar", [0,1])
    restecg = st.selectbox("ECG", [0,1,2])

with c2:
    thalach = st.number_input("Max Heart Rate", 60, 220, 150)
    exang = st.selectbox("Exercise Angina", [0,1])
    oldpeak = st.number_input("Oldpeak", 0.0, 6.5)
    slope = st.selectbox("Slope", [0,1,2])
    ca = st.selectbox("Major Vessels", [0,1,2,3])
    thal = st.selectbox("Thal", [1,2,3])

st.markdown("</div>", unsafe_allow_html=True)

# ================= PREDICTION =================
if st.button("🔍 GENERATE DIAGNOSIS REPORT", use_container_width=True):

    df = pd.DataFrame({
        "age":[age], "sex":[sex], "cp":[cp],
        "trestbps":[trestbps], "chol":[chol],
        "fbs":[fbs], "restecg":[restecg],
        "thalach":[thalach], "exang":[exang],
        "oldpeak":[oldpeak], "slope":[slope],
        "ca":[ca], "thal":[thal],
    })

    scaled = scaler.transform(df)
    pred = model.predict(scaled)[0]

    disease = disease_map[pred]

    # ================= DISPLAY =================
    st.success(f"### 🧠 Diagnosis Result:\n## {disease}")

    for tip in precautions[pred]:
        st.markdown(f"✅ {tip}")

    # ================= PDF =================
    pdf_file = create_pdf(patient_name, df, disease, precautions[pred])

    with open(pdf_file, "rb") as f:
        st.download_button(
            "📄 DOWNLOAD MEDICAL REPORT (PDF)",
            data=f,
            file_name=pdf_file,
            mime="application/pdf"
        )
