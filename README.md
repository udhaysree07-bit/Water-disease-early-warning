# Water Contamination Early-Warning System

A machine-learning prototype that estimates the contamination risk of a water sample from nine chemical measurements, and shows it as a **Low, Medium, or High** risk level through a web dashboard and a Telegram bot.

> **This is a learning prototype. It gives an estimated risk, not a laboratory result.**

## Problem
Unsafe drinking water causes water-borne illness, and lab testing is slow and not always available. This project explores how far simple chemical measurements can go in giving an early warning.

## Demo
| API test page | Dashboard | Telegram bot |
|---|---|---|
| ![API](docs/images/api_docs.png) | ![Dashboard](docs/images/dashboard.png) | ![Bot](docs/images/telegram_bot.png) |

## Architecture
```
Water measurements -> Model pipeline (model.joblib) -> FastAPI /predict -> Streamlit dashboard
                                                                        -> Telegram bot
```

## Dataset
- **Water Potability** (Kaggle): https://www.kaggle.com/datasets/adityakadiwal/water-potability
- 3,276 samples, nine chemical features, and a safe / not-safe label.
- The raw data is not stored in this repository. To rerun the notebooks, download it and place it at `data/raw/water_potability.csv`.
- The dataset has no location, date, or disease data (see Limitations).

## Model and Results
Scikit-learn pipeline: median imputation, then a Random Forest (300 trees, balanced class weights).

**Risk = P(not safe).** The risk cut-offs were chosen using cross-validated predictions on the training data. The test set (656 samples, 400 of them unsafe) was checked once.

| Risk level | Risk range | Test samples | Share truly unsafe |
|---|---|---|---|
| Low | below 0.4 | 82 | 25.6% |
| Medium | 0.4 to 0.6 | 321 | 61.1% |
| High | above 0.6 | 253 | 72.3% |

Overall, 61% of the test samples are unsafe.

| Operating point (unsafe = positive class) | Accuracy | Recall | Precision | F1 (unsafe) | Missed unsafe | False alarms |
|---|---|---|---|---|---|---|
| Always warn (baseline) | 0.610 | 1.000 | 0.610 | 0.758 | 0 | 256 |
| Warn at risk >= 0.4 | 0.671 | 0.948 | 0.660 | 0.778 | 21 | 195 |
| Warn at risk >= 0.5 (default) | 0.652 | 0.775 | 0.692 | 0.731 | 90 | 138 |
| High risk only (>= 0.6) | 0.562 | 0.458 | 0.723 | 0.560 | 217 | 70 |

Unsafe is the majority class (61%), so the unsafe-class F1 of "always warn" looks high. Macro F1 (average over both classes) is a fairer comparison: always warn = <0.379>, risk >= 0.4 = <0.570>, risk >= 0.5 = <0.620>, risk >= 0.6 = <0.562>.

The model was also explained with SHAP (see `notebooks/07_shap_explanations.ipynb`).

## How to Run
1. Clone the repository and open the folder.
2. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   source .venv/Scripts/activate      # Git Bash on Windows
   ```
3. Install the libraries (scikit-learn is pinned to 1.9.1 so the saved model loads correctly):
   ```bash
   pip install -r requirements.txt
   ```
4. Start the API (first terminal):
   ```bash
   uvicorn api.main:app --reload
   ```
   The API test page opens at `http://127.0.0.1:8000/docs`.
5. Start the dashboard (second terminal):
   ```bash
   streamlit run app/dashboard.py
   ```
   Then open `localhost:8501` in the browser.
6. Telegram bot (optional):
   - Create a bot with BotFather on Telegram and copy the token.
   - In a new terminal run `export TELEGRAM_TOKEN="your-token"`, then start the API first, then run `python bot/telegram_bot.py`.
   - In Telegram send, for example: `/check 7.0 196 20000 7.1 333 420 14 66 4.0`
   - The nine values are in this order: ph, Hardness, Solids, Chloramines, Sulfate, Conductivity, Organic_carbon, Trihalomethanes, Turbidity.
   - Never save the token in a file or upload it.

## Project Structure
```
api/         FastAPI backend
app/         Streamlit dashboard
bot/         Telegram bot
models/      Trained pipeline and evaluation files
notebooks/   Analysis and modeling notebooks
src/         Python scripts
docs/        Notes and screenshots
data/raw/    Raw data (not stored in Git)
```

## Notebooks
| Notebook | Content |
|---|---|
| 01_load_and_inspect | Loading and inspecting the data |
| 02_handle_missing_values | Median imputation without data leakage |
| 03_eda | Distributions, outliers, correlations |
| 04_baseline_model | Dummy baseline and logistic regression pipeline |
| 05_random_forest | Model comparison and feature importance |
| 06_tuning | Hyperparameter search with cross-validation |
| 07_shap_explanations | SHAP explanations |
| 08_risk_levels | Thresholds, risk levels, final evaluation |

## Limitations
- The model separates risk only modestly. Warning at risk >= 0.4 improves only slightly on warning for every sample.
- **Low risk does not mean safe.** About 1 in 4 Low samples were unsafe, and 54% of unsafe samples were not rated High.
- The Low group is small (82 test samples), so its percentage is uncertain.
- The dataset has no location, date, or disease data, so the output reflects chemical values only.
- This is a learning prototype and not a substitute for laboratory testing.

## Next Steps
Retrain the pipeline on water-quality data that has location and date, and add a district-level outlook.

## Team
- **Udhay**: data analysis, modeling, evaluation, explainability
- **<Vinaya>**: API, dashboard, Telegram bot