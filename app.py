import streamlit as st
import pandas as pd
import joblib

st.title("🌱 Smart Crop Recommendation System")
model = joblib.load('crop_recommendation_model.pkl')

N = st.number_input("Nitrogen (N)", 0, 140, 90)
P = st.number_input("Phosphorus (P)", 5, 145, 42)
K = st.number_input("Potassium (K)", 5, 205, 43)
ph = st.number_input("Soil pH", 3.5, 10.0, 6.8)
temp = st.number_input("Temperature (°C)", 8.0, 45.0, 32.0)
hum = st.number_input("Humidity (%)", 14.0, 100.0, 55.0)
rain = st.number_input("Rainfall (mm)", 20.0, 300.0, 45.0)

if st.button("Predict Best Crop"):
    data = pd.DataFrame([[N, P, K, temp, hum, ph, rain]], columns=['N', 'P', 'K', 'temperature', 'humidity', 'ph', 'rainfall'])
    st.success(f"Recommended Crop: {model.predict(data)[0].upper()}")
