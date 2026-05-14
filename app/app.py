import streamlit as st
import pickle
import pandas as pd

# Load trained model
with open("models/rainfall_prediction_model.pkl", "rb") as f:
    model = pickle.load(f)

# App title
st.title("Rainfall Prediction System")

st.write("Enter weather details to predict rainfall occurrence.")

# User inputs
month = st.number_input("Month", min_value=1, max_value=12)

season = st.number_input("Season (Encoded Value)")

station_name = st.number_input("Station Name (Encoded Value)")

state = st.number_input("State (Encoded Value)")

district = st.number_input("District (Encoded Value)")

avg_temp = st.number_input("Average Temperature")

min_temp = st.number_input("Minimum Temperature")

max_temp = st.number_input("Maximum Temperature")

wind_speed = st.number_input("Wind Speed")

air_pressure = st.number_input("Air Pressure")

elevation = st.number_input("Elevation")

latitude = st.number_input("Latitude")

longitude = st.number_input("Longitude")

# Prediction button
if st.button("Predict Rainfall"):

    input_data = pd.DataFrame([[
        month,
        season,
        station_name,
        state,
        district,
        avg_temp,
        min_temp,
        max_temp,
        wind_speed,
        air_pressure,
        elevation,
        latitude,
        longitude
    ]], columns=[
        'month',
        'season',
        'station_name',
        'state',
        'district',
        'avg_temp',
        'min_temp',
        'max_temp',
        'wind_speed',
        'air_pressure',
        'elevation',
        'latitude',
        'longitude'
    ])

    prediction = model.predict(input_data)

    if prediction[0] == 1:
        st.success("Rainfall Predicted")
    else:
        st.warning("No Rainfall Predicted")