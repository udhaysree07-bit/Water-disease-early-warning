# Backend, Dashboard and Telegram Bot: CPCB version (Person B)

## What it does
A user enters four quick readings of a lake, pond or tank: temperature, dissolved oxygen, pH and conductivity. The system estimates how likely the water body is to be classed Poor or Very Poor, and returns a risk probability, a Low / Medium / High level, and warnings.

Flow: four readings -> model -> FastAPI /predict -> dashboard (Streamlit) and Telegram bot.

## Screenshots
These were taken during development with an earlier temporary model, so their numbers differ from the final results in the table below. They show the interface and the replies, not the final model's output.

![API](images/cpcb_api.png)
![Dashboard](images/cpcb_dashboard.png)
![Telegram bot](images/cpcb_telegram.png)

## Model (trained by Person A)
- File: `models/india_field_model.joblib` (details in `models/india_field_model_info.json`).
- Pipeline: median imputer, scaler, Random Forest with 200 trees. Inputs in order: temperature, pH, conductivity, dissolved oxygen.
- Target: Poor or Very Poor (1) versus Excellent or Good (0), a CPCB-style class built from dissolved oxygen, BOD and pH.
- Validation: whole states held out. AUC about 0.87 on repeated hold-outs (standard deviation 0.11) and 0.90 out-of-fold.
- Levels: Low at risk 0.11 or below, Medium between 0.11 and 0.26, High at 0.26 or above. The cut-offs were chosen to catch about 90% of unsafe stations.
- In the hold-out check, the share of unsafe stations was about 15% for Low, 32% for Medium and 63% for High, with large differences between states. Levels are indicative only.

## Test results (final model)
| Input (temperature, oxygen, pH, conductivity) | Result |
|---|---|
| 26, 5.6, 7.5, 789 | Medium, 0.216 |
| 26.5, 3.0, 7.4, 1258 | High, 1.0 |
| 25, 6.9, 7.6, 292 | Low, 0.009 |
| pH 20 | Rejected |
| Missing value or text | Rejected |

The API, dashboard and bot gave the same result for the same inputs.

## Data
- Processed CPCB-NWMP 2024 Water Quality Dataset (683 stations: lakes, ponds, tanks), Mendeley Data, contributor Neetha Grace, DOI 10.17632/6rhkyn9phm.1. Check the licence on the dataset page.
- The data file is not stored in this repository.

## How to run
1. `pip install -r requirements.txt` (scikit-learn 1.9.1 is needed to load the model).
2. `uvicorn api.main:app --reload`
3. `streamlit run app/dashboard.py`
4. Telegram bot: set the `TELEGRAM_TOKEN` environment variable (never save it in a file), then `python bot/telegram_bot.py`

## Honest notes
- The stations are lakes, ponds and tanks. This is not a drinking-water test and not a disease predictor.
- The class is built from dissolved oxygen, BOD and pH only. It is not a drinking-water safety label, and it does not use bacteria counts.
- Dissolved oxygen and pH are inputs and also part of the label rule, so the scores are partly a reconstruction of the rule.
- Many coastal lakes with very high conductivity are classed Good or Excellent, so the class does not mean the water is drinkable.
- Each row in the data is a station's yearly average, so accuracy on a single field reading is likely lower.
- High does not mean the water is likely unsafe. It means the risk is much higher than average.