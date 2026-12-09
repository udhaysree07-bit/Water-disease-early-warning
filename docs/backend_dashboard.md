# Backend and Dashboard (Person B)

## What it does
- `api/main.py`: a FastAPI backend. It loads a saved model and returns "likely safe" or "likely not safe" for 9 water measurements.
- `app/dashboard.py`: a Streamlit page where the user types the values and sees the result.

## How to run
1. Install libraries: `pip install -r requirements.txt`
2. Put `water_potability.csv` in the `data` folder (download from Kaggle).
3. Create the model file: `python src/feature_importance.py`
4. Start the API (first window): `uvicorn api.main:app --reload`
5. Start the dashboard (second window): `streamlit run app/dashboard.py`
6. Open `localhost:8501` in the browser.

## Honest notes
- The model is a practice model trained on the Kaggle Water Potability dataset. It reached about 67% accuracy, because this dataset is hard.
- The result is a risk estimate for learning, not a real water test.
- The real model will use village-level data (JJM dataset), once it is available.