import os

import requests
import streamlit as st

# Inside Compose the API is reachable by its service name
API_URL = os.getenv("API_URL", "http://api:8000")

st.set_page_config(page_title="Iris Classifier", page_icon="🌸")
st.title("🌸 Iris Classifier")
st.write("Enter the flower measurements in centimetres.")

with st.form("measurements"):
    col1, col2 = st.columns(2)
    sepal_length = col1.number_input("Sepal length (cm)", 0.0, 10.0, 5.1, 0.1)
    sepal_width = col2.number_input("Sepal width (cm)", 0.0, 10.0, 3.5, 0.1)
    petal_length = col1.number_input("Petal length (cm)", 0.0, 10.0, 1.4, 0.1)
    petal_width = col2.number_input("Petal width (cm)", 0.0, 10.0, 0.2, 0.1)
    submitted = st.form_submit_button("Predict")

if submitted:
    payload = {
        "feature_array": [sepal_length, sepal_width, petal_length, petal_width]
    }
    try:
        response = requests.post(f"{API_URL}/predict", json=payload, timeout=10)
        response.raise_for_status()
        species = response.json()["prediction"]["class_name"]
    except requests.RequestException as error:
        st.error(f"Could not get a prediction from the API: {error}")
    else:
        st.success(f"Predicted species: **{species.capitalize()}**")
