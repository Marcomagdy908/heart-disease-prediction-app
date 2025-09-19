import streamlit as st
import pandas as pd
import joblib
import numpy as np
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler


model = joblib.load('models/final_model.pkl')
scaler = joblib.load('models/scaler.pkl')

st.title('Heart Disease Prediction')
st.write("This app uses a machine learning model to predict the likelihood of a patient having heart disease based on their medical data. Please enter the patient's information in the sidebar.")

st.sidebar.header('Patient Information')

def user_input():
    thalach = st.sidebar.slider('Maximum Heart Rate Achieved', 40, 250, 100)
    ca = st.sidebar.slider('Number of Major Vessels', 0, 4, 1)
    cp_options = {'Typical Angina': 1, 'Atypical Angina': 2, 'Non-anginal Pain': 3, 'Asymptomatic': 4}
    cp = st.sidebar.selectbox('Chest Pain Type', options=list(cp_options.keys()))
    cp_4 = 1 if cp == 'Asymptomatic' else 0 

    oldpeak = st.sidebar.slider('ST Depression Induced by Exercise', 0.0, 8.0, 1.0)
    
    thal_options = {'Normal': 3, 'Fixed Defect': 6, 'Reversible Defect': 7}
    thal = st.sidebar.selectbox('Thalassemia (thal)', options=list(thal_options.keys()))
    thal_7_0 = 1 if thal == 'Reversible Defect' else 0 

    age = st.sidebar.slider('Age', 1, 110, 55)
    chol = st.sidebar.slider('Serum Cholesterol in mg/dl', 100, 600, 240)
    exang = st.sidebar.selectbox('Exercise Induced Angina', ('No', 'Yes'))
    exang = 1 if exang == 'Yes' else 0

    trestbps = st.sidebar.slider('Resting Blood Pressure', 40, 250, 130)

    slope_options = {'Upsloping': 1, 'Flat': 2, 'Downsloping': 3}
    slope = st.sidebar.selectbox('Slope of the Peak Exercise ST Segment', options=list(slope_options.keys()))
    slope_2 = 1 if slope == 'Flat' else 0

    data = {
        'thalach': thalach,
        'ca': ca,
        'cp_4': cp_4,
        'oldpeak': oldpeak,
        'thal_7.0': thal_7_0,
        'age': age,
        'chol': chol,
        'exang': exang,
        'trestbps': trestbps,
        'slope_2': slope_2
    }

    features = pd.DataFrame(data, index=[0])
    
    return features

df = user_input()
st.subheader('Patient Input Parameters')
st.write(df)

if st.button('Predict'):
    model_feature_order = [
        'thalach', 'ca', 'cp_4', 'oldpeak', 'thal_7.0', 
        'age', 'chol', 'exang', 'trestbps', 'slope_2'
    ]

    numerical_cols = ['age', 'trestbps', 'chol', 'thalach', 'oldpeak', 'ca']
    df[numerical_cols] = scaler.transform(df[numerical_cols])
    prediction = model.predict(df)

    prediction_proba = model.predict_proba(df)

    st.subheader('Prediction Result')
    
    if prediction[0] == 1:
        st.error('The model predicts this patient **IS LIKELY** to have heart disease.')
        st.write(f"**Confidence:** {prediction_proba[0][1]*100:.2f}%")
    else:
        st.success('The model predicts this patient **IS NOT LIKELY** to have heart disease.')
        st.write(f"**Confidence:** {prediction_proba[0][0]*100:.2f}%")
