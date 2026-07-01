import pandas as pd
import numpy as np
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler

# ----------------------------
# Train or Load Model (simple version)
# ----------------------------

class AnomalyDetector:

    def __init__(self):
        self.model = IsolationForest(
            n_estimators=100,
            contamination=0.05,
            random_state=42
        )
        self.scaler = StandardScaler()

    def fit(self, X):
        X_scaled = self.scaler.fit_transform(X)
        self.model.fit(X_scaled)

    def predict(self, X):
        X_scaled = self.scaler.transform(X)
        preds = self.model.predict(X_scaled)

        # Convert:
        # -1 → anomaly (1)
        # 1 → normal (0)
        return np.where(preds == -1, 1, 0)

    def score_samples(self, X):
        X_scaled = self.scaler.transform(X)
        return self.model.decision_function(X_scaled)


# ----------------------------
# Create global instance (for import use)
# ----------------------------

iso_model = AnomalyDetector()