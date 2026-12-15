import joblib
import pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Water Safety Early Warning API")

model = joblib.load("models/final_water_model.joblib")


class WaterSample(BaseModel):
    ph: float
    Hardness: float
    Solids: float
    Chloramines: float
    Sulfate: float
    Conductivity: float
    Organic_carbon: float
    Trihalomethanes: float
    Turbidity: float


@app.get("/")
def home():
    return {"message": "Water safety API is running"}


@app.post("/predict")
def predict(sample: WaterSample):
    data = pd.DataFrame([sample.model_dump()])
    prob_safe = float(model.predict_proba(data)[0][1])
    label = "likely safe" if prob_safe >= 0.5 else "likely not safe"
    return {
        "result": label,
        "probability_safe": round(prob_safe, 3),
        "note": "Risk estimate for learning only, not a medical or official test.",
    }