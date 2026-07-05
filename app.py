import streamlit as st

st.set_page_config(
    page_title="Loan Approval Prediction",
    page_icon="🏦",
    layout="wide"
)

import pandas as pd
import joblib
import plotly.graph_objects as go
model = joblib.load("loan_model.pkl")
feature_names = joblib.load("feature_names.pkl")
st.title(" Loan Approval Prediction System")

st.sidebar.header("Project Information")

st.sidebar.write("### Model")
st.sidebar.write("Decision Tree Classifier")

st.sidebar.write("### Accuracy")
st.sidebar.success("82%")

st.sidebar.write("### Algorithm")
st.sidebar.write("GridSearchCV Optimized Decision Tree")

st.sidebar.write("---")

st.sidebar.write("### Features Used")

st.sidebar.write("""
✔ Applicant Income

✔ Coapplicant Income

✔ Loan Amount

✔ Credit History

✔ Property Area

✔ Education

✔ Dependents

✔ Gender

✔ Married

✔ Self Employed
""")

st.markdown("""
This application predicts whether a loan application is likely to be **Approved** or **Rejected**
using a **Decision Tree Classifier**.
""")

col1, col2 = st.columns(2)

with col1:
    applicantincome = st.number_input(
        "Applicant Income (₹)",
        min_value=150,
        max_value=81000,
        value=150
    )

    coapplicantincome = st.number_input(
        "Coapplicant Income (₹)",
        min_value=0,
        max_value=41667,
        value=0
    )

    loanamount = st.number_input(
    "Loan Amount (₹)",
    min_value=9000,
    max_value=700000,
    value=9000,
    step=1000
)

    loan_amount_term = st.selectbox(
        "Loan Amount Term (Months)",
        [12, 36, 60, 84, 120, 180, 240, 300, 360, 480],
        index=0
    )

    credit_history = st.selectbox(
        "Credit History",
        [0, 1]
    )

    gender = st.selectbox(
        "Gender",
        ["Female", "Male"]
    )

with col2:
    married = st.selectbox("Married", ["No", "Yes"])
    dependents = st.selectbox("Dependents", ["0", "1", "2", "3+"])
    education = st.selectbox("Education", ["Graduate", "Not Graduate"])
    self_employed = st.selectbox("Self Employed", ["No", "Yes"])
    property_area = st.selectbox("Property Area", ["Rural", "Semiurban", "Urban"])

    col1, col2 = st.columns(2)

    loanamount = loanamount / 1000

input_data = pd.DataFrame({
    "applicantincome": [applicantincome],
    "coapplicantincome": [coapplicantincome],
    "loanamount": [loanamount],
    "loan_amount_term": [loan_amount_term],
    "credit_history": [credit_history],
    "gender_male": [1 if gender == "Male" else 0],
    "married_yes": [1 if married == "Yes" else 0],
    "dependents_1": [1 if dependents == "1" else 0],
    "dependents_2": [1 if dependents == "2" else 0],
    "dependents_3+": [1 if dependents == "3+" else 0],
    "education_not graduate": [1 if education == "Not Graduate" else 0],
    "self_employed_yes": [1 if self_employed == "Yes" else 0],
    "property_area_semiurban": [1 if property_area == "Semiurban" else 0],
    "property_area_urban": [1 if property_area == "Urban" else 0]
})

input_data = input_data.reindex(columns=feature_names, fill_value=0)

st.write("### Input Data")
st.dataframe(input_data)

if st.button("Predict Loan Status"):

    prediction = model.predict(input_data)
    probability = model.predict_proba(input_data)

    if prediction[0] == 1:

        st.success("✅ Loan Approved")

        st.write("### Approval Probability")

        confidence = float(probability[0][1])

        # Progress Bar
        st.progress(confidence)

        st.write(f"**Confidence:** {confidence*100:.2f}%")

        # Confidence Level
        if confidence >= 0.90:
            st.success("🟢 Confidence Level: HIGH")
        elif confidence >= 0.70:
            st.warning("🟡 Confidence Level: MEDIUM")
        else:
            st.error("🔴 Confidence Level: LOW")

    else:

        st.error("❌ Loan Rejected")

        st.write("### Rejection Probability")

        confidence = float(probability[0][0])

        # Progress Bar
        st.progress(confidence)

        st.write(f"**Confidence:** {confidence*100:.2f}%")

        # Confidence Level
        if confidence >= 0.90:
            st.success("🟢 Confidence Level: HIGH")
        elif confidence >= 0.60:
            st.warning("🟡 Confidence Level: MEDIUM")
        else:
            st.error("🔴 Confidence Level: LOW")