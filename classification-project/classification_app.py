import streamlit as st
import pandas as pd
import joblib

# Load trained model
model = joblib.load("classification_model.joblib")

# Application title
st.title("Heart Disease Prediction")
st.write(
    "Enter patient information below to generate "
    "a machine learning prediction."
)

st.header("Patient Information")

age = st.number_input(
    "Age",
    min_value=1,
    max_value=120,
    value=50
)

sex_label = st.selectbox(
    "Sex",
    ["Female", "Male"]
)
sex = 0 if sex_label == "Female" else 1

cp = st.selectbox(
    "Chest Pain Type",
    [1, 2, 3, 4]
)

trestbps = st.number_input(
    "Resting Blood Pressure",
    min_value=50,
    max_value=250,
    value=120
)

chol = st.number_input(
    "Cholesterol",
    min_value=50,
    max_value=600,
    value=200
)

fbs = st.selectbox(
    "Fasting Blood Sugar > 120 mg/dl",
    [0, 1]
)

restecg = st.selectbox(
    "Resting ECG",
    [0, 1, 2]
)

thalach = st.number_input(
    "Maximum Heart Rate Achieved",
    min_value=50,
    max_value=250,
    value=150
)

exang = st.selectbox(
    "Exercise Induced Angina",
    [0, 1]
)

oldpeak = st.number_input(
    "ST Depression (Oldpeak)",
    min_value=0.0,
    max_value=10.0,
    value=1.0,
    step=0.1
)

slope = st.selectbox(
    "Slope of Peak Exercise ST Segment",
    [1, 2, 3]
)

ca = st.selectbox(
    "Number of Major Vessels",
    [0, 1, 2, 3]
)

thal = st.selectbox(
    "Thalassemia",
    [3, 6, 7]
)

if st.button("Predict"):

    # Organize inputs into a DataFrame
    input_data = pd.DataFrame([{
        "age": age,
        "sex": sex,
        "cp": cp,
        "trestbps": trestbps,
        "chol": chol,
        "fbs": fbs,
        "restecg": restecg,
        "thalach": thalach,
        "exang": exang,
        "oldpeak": oldpeak,
        "slope": slope,
        "ca": ca,
        "thal": thal
    }])

    # Generate prediction
    prediction = model.predict(input_data)[0]

    # Display result
    st.subheader("Prediction Result")

    if prediction == 0:
        st.success("Prediction: No Heart Disease Detected")
    else:
        st.warning("Prediction: Heart Disease Detected")

    st.caption(
        "This application is an educational machine learning "
        "demonstration and is not a medical diagnostic tool."
    )