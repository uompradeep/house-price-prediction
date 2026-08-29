import streamlit as st
import pandas as pd
import joblib


# Page configuration
st.set_page_config(
    page_title="House Price Predictor",
    page_icon="🏠",
    layout="centered"
)


# Load model
model = joblib.load("house_price_model.pkl")


# Title
st.title("🏠 House Price Prediction")

st.write(
    "Enter the house information below and click "
    "**Predict House Price**."
)


# Input fields

house_size = st.number_input(
    "House Size (sqft)",
    min_value=500,
    max_value=5000,
    value=1500,
    step=50
)

bedrooms = st.number_input(
    "Number of Bedrooms",
    min_value=1,
    max_value=10,
    value=3,
    step=1
)

bathrooms = st.number_input(
    "Number of Bathrooms",
    min_value=1,
    max_value=10,
    value=2,
    step=1
)

house_age = st.number_input(
    "House Age (Years)",
    min_value=0,
    max_value=100,
    value=10,
    step=1
)

distance_city = st.number_input(
    "Distance from City Centre (km)",
    min_value=0.0,
    max_value=100.0,
    value=10.0,
    step=0.5
)

garage = st.selectbox(
    "Garage",
    ["Yes", "No"]
)


# Convert garage value
has_garage = 1 if garage == "Yes" else 0


# Prediction button
if st.button("Predict House Price"):

    input_data = pd.DataFrame(
        [
            {
                "house_size_sqft": house_size,
                "bedrooms": bedrooms,
                "bathrooms": bathrooms,
                "house_age_years": house_age,
                "distance_city_km": distance_city,
                "has_garage": has_garage
            }
        ]
    )

    prediction = model.predict(input_data)

    predicted_price = prediction[0]

    st.success(
        f"Estimated House Price: ${predicted_price:,.2f}"
    )