# Backend, Dashboard and Telegram Bot (Person B)

## How the parts connect

```
Water measurements -> Model (model.joblib) -> FastAPI /predict -> Dashboard (Streamlit)
                                                              -> Telegram bot
```

- `api/main.py`: FastAPI backend. It loads a saved model and returns "likely safe" or "likely not safe" with a probability.
- `app/dashboard.py`: Streamlit page where a user types the 9 water values and sees the result.
- `bot/telegram_bot.py`: Telegram bot. The user sends `/check` with 9 values and gets the same result in chat.

## Screenshots

### API test page
![API test page](images/api_docs.png)

### Dashboard
![Dashboard](images/dashboard.png)

### Telegram bot
![Telegram bot](images/telegram_bot.png)

## How to run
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
- The model was trained by Person A on the Kaggle Water Potability dataset (Random Forest in a pipeline with median imputation).
- Preliminary evaluation by Person B on a held-out
test set of 656 samples: about 65% accuracy and a macro F1 of 0.62. It catches about 78% of
unsafe water samples and misses about 22%.Person A is currently conducting the formal
evaluation, and her final results will replace these preliminary numbers.
- The safe and unsafe samples look very similar in this dataset, which limits what any model can learn.
- The result is a risk estimate for learning, not a real water test.
- The real model will use village-level data (JJM dataset) once it is available.
- Secrets such as the Telegram token and large data files are not stored in this repository.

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
