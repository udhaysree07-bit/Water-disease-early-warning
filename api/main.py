import joblib
import pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="Water Safety Early Warning API")

model = joblib.load("models/model.joblib")


class WaterSample(BaseModel):
    ph: float = Field(ge=0, le=14)
    Hardness: float = Field(ge=0)
    Solids: float = Field(ge=0)
    Chloramines: float = Field(ge=0)
    Sulfate: float = Field(ge=0)
    Conductivity: float = Field(ge=0)
    Organic_carbon: float = Field(ge=0)
    Trihalomethanes: float = Field(ge=0)
    Turbidity: float = Field(ge=0)


@app.get("/")
def home():
    return {"message": "Water safety API is running"}


@app.post("/predict")
def predict(sample: WaterSample):
    data = pd.DataFrame([sample.model_dump()])

    risk = float(model.predict_proba(data)[0][0])

    if risk < 0.4:
        level = "Low"
    elif risk <= 0.6:
        level = "Medium"
    else:
        level = "High"

    return {
        "risk_probability": round(risk, 3),
        "risk_level": level,
        "note": "Risk estimate for learning only, not an official water safety test."
    }