# Backend, Dashboard and Telegram Bot: CPCB version (Person B)

## What it does
A user enters four quick readings of a lake, pond or tank: temperature, dissolved oxygen, pH and conductivity. The system estimates how likely the water body is to be classed Poor or Very Poor by CPCB-style criteria, and returns a risk probability, a Low / Medium / High level, and warnings.

Flow: four readings -> model -> FastAPI /predict -> dashboard (Streamlit) and Telegram bot.

## Screenshots
![API](images/cpcb_api.png)
![Dashboard](images/cpcb_dashboard.png)
![Telegram bot](images/cpcb_telegram.png)

## Test results (temporary model)
| Input (temperature, oxygen, pH, conductivity) | Result |
|---|---|
| 26, 5.6, 7.5, 789 | Low, 0.26 |
| 25, 6.9, 7.6, 292 | Low, 0.025 |
| 26.5, 3.0, 7.4, 1258 | High, 1.0, warning shown |
| 45, 5.6, 7.5, 789 | Low, 0.37, range warning shown |
| pH 20 | Rejected |
| Missing value or text | Rejected |

The API, dashboard and bot gave the same result for the same inputs.

## Data
- Processed CPCB-NWMP 2024 Water Quality Dataset (683 stations: lakes, ponds, tanks), Mendeley Data, contributor Neetha Grace, DOI 10.17632/6rhkyn9phm.1. Check the licence on the dataset page.
- The data file is not stored in this repository.

## How to run
1. `pip install -r requirements.txt`
2. Set `MODEL_PATH` at the top of `api/main.py` to the model file. It currently points to a temporary placeholder model that exists only on the author's laptop.
3. `uvicorn api.main:app --reload`
4. `streamlit run app/dashboard.py`
5. Telegram bot: set the `TELEGRAM_TOKEN` environment variable (never save it in a file), then `python bot/telegram_bot.py`

## Honest notes
- The stations are lakes, ponds and tanks. This is not a drinking-water test and not a disease predictor.
- Only the quick readings are used as inputs, because the class is built from a rule over measurements.
- Many coastal lakes with very high conductivity are classed Good or Excellent, so the class does not mean the water is drinkable.
- Each row in the data is a station's yearly average, so real field accuracy is likely lower.
- The temporary model was trained on all stations with no held-out test set, so its probabilities (for example 1.0) are overconfident. No accuracy figure is reported for it.
- The Low / Medium / High cut-offs (0.4 and 0.6) are placeholders.