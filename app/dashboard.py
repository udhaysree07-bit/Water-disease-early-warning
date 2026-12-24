import requests
import streamlit as st

API_URL = "http://127.0.0.1:8000/predict"

st.title("Water Quality Early Warning")
st.write(
    "Enter quick field readings. The estimate shows how likely the water body is "
    "to be classed Poor or Very Poor by CPCB-style criteria. "
    "For learning only. Not a drinking-water test."
)

temperature = st.number_input("Temperature (°C)", 0.0, 50.0, 26.0)
dissolved_oxygen = st.number_input("Dissolved oxygen (mg/L)", 0.0, 20.0, 5.6)
ph = st.number_input("pH", 0.0, 14.0, 7.5)
conductivity = st.number_input("Conductivity (µmho/cm)", 1.0, 500000.0, 789.0)


def show(result):
    level = result["risk_level"]
    if level == "High":
        st.error("Risk level: High")
    elif level == "Medium":
        st.warning("Risk level: Medium")
    else:
        st.success("Risk level: Low")
    st.write("Risk probability:", result["risk_probability"])
    st.progress(min(max(result["risk_probability"], 0.0), 1.0))
    for message in result["warnings"]:
        st.info(message)
    st.caption(result["note"])


if st.button("Check water"):
    payload = {
        "temperature": temperature,
        "dissolved_oxygen": dissolved_oxygen,
        "ph": ph,
        "conductivity": conductivity,
    }
    try:
        response = requests.post(API_URL, json=payload, timeout=10)
    except requests.RequestException as error:
        st.warning("Could not reach the API. Is the server running?")
        st.write(error)
    else:
        if response.status_code == 422:
            st.error("One of the values is not physically possible. Please check the inputs.")
        elif response.ok:
            show(response.json())
        else:
            st.error(f"The API returned an error ({response.status_code}).")