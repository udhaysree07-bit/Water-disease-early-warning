import numpy as np

SKEWED = ["FColi_mean", "TColi_mean", "Cond_mean", "Nitrate_mean"]

def log_features(X):
    """Log-transform the skewed columns so extreme values do not dominate."""
    X = X.copy()
    for col in SKEWED:
        X[col] = np.log10(1 + X[col].clip(lower=0))
    return X
