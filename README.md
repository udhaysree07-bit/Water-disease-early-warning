# Water-disease-early-warning

Person A: Udhay (Data and AI)

## Backend, Dashboard and Telegram Bot
See [docs/backend_dashboard.md](docs/backend_dashboard.md) for how the API, dashboard and bot work, with screenshots and run steps.

## Results and Limitations

**Data:** Water Potability dataset (Kaggle), 3,276 samples, split 80/20 with a fixed random seed.
**Model:** scikit-learn pipeline (median imputation + Random Forest with 300 trees, balanced class weights).
**Risk definition:** risk = P(not safe). Cut-offs were chosen using cross-validated predictions on the training data, and the test set was checked once.

| Risk level | Risk range | Test samples | Share truly unsafe |
|---|---|---|---|
| Low | below 0.4 | 82 | 25.6% |
| Medium | 0.4 to 0.6 | 321 | 61.1% |
| High | above 0.6 | 253 | 72.3% |

Overall, 61% of test samples are unsafe.

**Alert at risk >= 0.4 (test set):** accuracy 0.671, unsafe recall 0.948, precision 0.660, F1 0.778. It missed 21 of about 400 unsafe samples and raised 195 false alarms, flagging 87.5% of all samples.

**Limitations**
- The model ranks samples by risk with modest discrimination. Always warning would already give 61% precision.
- Low risk does not mean safe: about 1 in 4 Low samples were unsafe.
- The Low group is small (82 samples), so its percentage is uncertain.
- The dataset has no location or date, and no disease cases. The output estimates water-quality risk from chemical values only.
- This is a learning prototype and is not a substitute for laboratory testing.

| Operating point (unsafe = positive) | Accuracy | Recall | Precision | F1 (unsafe) | Missed unsafe | False alarms |
|---|---|---|---|---|---|---|
| Always warn (baseline) | 0.610 | 1.000 | 0.610 | 0.758 | 0 | 256 |
| Warn at risk >= 0.4 | 0.671 | 0.948 | 0.660 | 0.778 | 21 | 195 |
| Warn at risk >= 0.5 (default) | 0.652 | 0.775 | 0.692 | 0.731 | 90 | 138 |
| High risk only (>= 0.6) | 0.562 | 0.458 | 0.723 | 0.560 | 217 | 70 |

Unsafe is the majority class (61%), so the unsafe-class F1 of "always warn" looks high. Macro F1 (both classes) is a fairer comparison: <your printed values>.