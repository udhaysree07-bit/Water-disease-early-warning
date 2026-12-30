import joblib
import pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="Water Quality Early Warning API")

# Model and cut-offs from Person A (see models/india_field_model_info.json)
MODEL_PATH = "models/india_field_model.joblib"
LOW_CUT = 0.11   # risk <= 0.11 -> Low
HIGH_CUT = 0.26  # risk >= 0.26 -> High

model = joblib.load(MODEL_PATH)

# The model needs these columns in exactly this order
MODEL_COLUMNS = ["Temp_mean", "pH_mean", "Cond_mean", "DO_mean"]

# API field name -> model column
COLUMNS = {
    "temperature": "Temp_mean",
    "ph": "pH_mean",
    "conductivity": "Cond_mean",
    "dissolved_oxygen": "DO_mean",
}

# Range seen in the training data (min, max)
SEEN = {
    "temperature": (9.0, 32.0),
    "dissolved_oxygen": (0.3, 11.0),
    "ph": (4.6, 10.2),
    "conductivity": (18.5, 35000.0),
}


class WaterSample(BaseModel):
    temperature: float = Field(ge=0, le=50, description="Temperature in degrees C")
    dissolved_oxygen: float = Field(ge=0, le=20, description="Dissolved oxygen in mg/L")
    ph: float = Field(ge=0, le=14, description="pH")
    conductivity: float = Field(gt=0, le=500000, description="Conductivity in umho/cm")


@app.get("/")
def home():
    return {"message": "Water quality API is running"}


@app.post("/predict")
def predict(sample: WaterSample):
    values = sample.model_dump()
    row = {COLUMNS[name]: value for name, value in values.items()}
    frame = pd.DataFrame([row], columns=MODEL_COLUMNS)
    risk = float(model.predict_proba(frame)[0][1])

    if risk >= HIGH_CUT:
        level = "High"
    elif risk > LOW_CUT:
        level = "Medium"
    else:
        level = "Low"

    warnings = []
    for name, value in values.items():
        low, high = SEEN[name]
        if value < low or value > high:
            warnings.append(
                f"{name} = {value} is outside the range the model has seen "
                f"({low} to {high}), so this estimate is less reliable."
            )

    return {
        "risk_probability": round(risk, 3),
        "risk_level": level,
        "warnings": warnings,
        "note": (
            "Estimate of how likely a surface-water body is to be classed Poor or "
            "Very Poor, a CPCB-style class built from dissolved oxygen, BOD and pH. "
            "Levels are indicative. For learning only. Not a drinking-water test."
        ),
    }