import streamlit as st
import numpy as np
import joblib

# Load model
model = joblib.load("model.pkl")

st.set_page_config(page_title="Bankruptcy Prediction", layout="centered")

st.title(" Bankruptcy Prevention System")
st.write("Predict whether a company is likely to go bankrupt based on risk factors.")

st.markdown("---")

# User inputs
industrial_risk = st.selectbox("Industrial Risk", [0, 0.5, 1])
management_risk = st.selectbox("Management Risk", [0, 0.5, 1])
financial_flexibility = st.selectbox("Financial Flexibility", [0, 0.5, 1])
credibility = st.selectbox("Credibility", [0, 0.5, 1])
competitiveness = st.selectbox("Competitiveness", [0, 0.5, 1])
operating_risk = st.selectbox("Operating Risk", [0, 0.5, 1])

if st.button("Predict"):
    input_data = np.array([[industrial_risk,
                            management_risk,
                            financial_flexibility,
                            credibility,
                            competitiveness,
                            operating_risk]])

    prediction = model.predict(input_data)[0]

    if prediction == 1:
        st.error(" Company is likely to go BANKRUPT")
    else:
        st.success(" Company is NOT likely to go bankrupt")