
import requests
import streamlit as st

API_URL = "http://127.0.0.1:8000/predict"

st.title("Water Safety Early Warning")
st.write("Enter water test values to get a risk estimate. For learning only.")

left, right = st.columns(2)

with left:
    ph = st.number_input("pH", 0.0, 14.0, 7.0)
    hardness = st.number_input("Hardness", 0.0, 400.0, 196.0)
    solids = st.number_input("Solids", 0.0, 70000.0, 20000.0)
    chloramines = st.number_input("Chloramines", 0.0, 15.0, 7.1)
    sulfate = st.number_input("Sulfate", 0.0, 500.0, 333.0)

with right:
    conductivity = st.number_input("Conductivity", 0.0, 800.0, 420.0)
    organic_carbon = st.number_input("Organic carbon", 0.0, 30.0, 14.0)
    trihalomethanes = st.number_input("Trihalomethanes", 0.0, 130.0, 66.0)
    turbidity = st.number_input("Turbidity", 0.0, 7.0, 4.0)

if st.button("Check water"):
    payload = {
        "ph": ph,
        "Hardness": hardness,
        "Solids": solids,
        "Chloramines": chloramines,
        "Sulfate": sulfate,
        "Conductivity": conductivity,
        "Organic_carbon": organic_carbon,
        "Trihalomethanes": trihalomethanes,
        "Turbidity": turbidity,
    }

    try:
        response = requests.post(API_URL, json=payload, timeout=10)
        response.raise_for_status()
        result = response.json()

        risk = result["risk_probability"]
        level = result["risk_level"]

        st.subheader("Water Risk Assessment")

        if level == "Low":
            st.success("Risk Level: Low")
        elif level == "Medium":
            st.warning("Risk Level: Medium")
        else:
            st.error("Risk Level: High")

        st.write("Risk Probability:", risk)
        st.progress(risk)
        st.caption(result["note"])

    except Exception as error:
        st.warning("Could not reach the API. Is the server running?")
        st.write(error)
