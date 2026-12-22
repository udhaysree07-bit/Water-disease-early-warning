# Backend, Dashboard and Telegram Bot (Person B)

## How the parts connect

```
Water measurements -> Model (model.joblib) -> FastAPI /predict -> Dashboard (Streamlit)
                                                              -> Telegram bot
```

- `api/main.py`: FastAPI backend. It loads the saved model and returns
  a risk probability, a Low, Medium or High risk level, and a warning
  that the prediction is not an official water safety test.
- `app/dashboard.py`: Streamlit page where users enter nine water-quality measurements and view the risk estimate.
- `bot/telegram_bot.py`: Telegram bot that accepts `/check` with nine values and returns the risk estimate in chat.
## Screenshots

### API test page

![API test page](images/api_docs.png)

### Dashboard

![Dashboard](images/dashboard.png)

### Telegram bot

![Telegram bot](images/telegram_bot.png)

## How to run

1. Install libraries: `pip install -r requirements.txt`
2. The trained model is included in `models/model.joblib` (trained by Person A).
3. Use the same scikit-learn version as in `requirements.txt` (1.9.1).
4. Start the API (first terminal): `uvicorn api.main:app --reload`
5. Start the dashboard (second terminal): `streamlit run app/dashboard.py`
6. Open `localhost:8501` in the browser.

### Telegram bot

1. Create a bot with BotFather on Telegram and copy the token.
2. In a new terminal run: `export TELEGRAM_TOKEN="your-token"` (never save the token in a file or upload it).
3. Start the API first, then run: `python bot/telegram_bot.py`
4. In Telegram send: `/check 7.0 196 20000 7.1 333 420 14 66 4.0`

## Honest notes

- Person A trained the Random Forest model on the Kaggle Water
  Potability dataset using a pipeline with median imputation.
- The final evaluation used a held-out test set of 656 samples.
- At the 0.4 alert threshold, accuracy was 67.1%, unsafe recall
  was 94.8%, and unsafe F1 was 0.778. The model missed 21 unsafe
  samples and produced 195 false alarms.
- At the default 0.5 threshold, accuracy was 65.2%, unsafe recall
  was 77.5%, and unsafe F1 was 0.731.
- At the 0.6 threshold, accuracy was 56.2%, unsafe recall was
  45.8%, and unsafe F1 was 0.560. The model missed 217 unsafe
  samples and produced 70 false alarms.
- Lower thresholds catch more unsafe samples but produce more
  false alarms. Higher thresholds reduce false alarms but miss
  more unsafe samples.
- Low risk does not guarantee that water is safe to drink.
- Predictions are learning-only risk estimates, not official
  water safety test results.
- Future work includes evaluating the model using village-level
  water-quality data when available.
- Secrets such as the Telegram token must not be stored in
  this repository.

## API Validation Testing

| Test case | Actual response | Status |
|---|---|---|
| Negative values | 422 | Passed |
| Zero values | 200 | Passed |
| Empty JSON value | 422 | Passed |
| Missing required field | 422 | Passed |
| Text instead of a number | 422 | Passed |
| Valid water-quality measurements | 200 | Passed |

### Final valid request

- Risk probability: 0.677
- Risk level: High
- Learning-only warning returned.

### Cross-component testing

Low, Medium and High risk predictions were tested using the FastAPI
backend, Streamlit dashboard and Telegram bot.

For the same nine water-quality inputs, all three components returned
matching risk probabilities and risk levels.

The predictions are learning-only risk estimates, not official water
safety test results.
