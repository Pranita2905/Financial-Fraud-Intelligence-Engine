import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from xgboost import XGBClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score

import joblib
import os

# ----------------------------
# Load Dataset
# ----------------------------
DATA_PATH = "data/processed/transactions_featured.csv"

df = pd.read_csv(DATA_PATH)

print("Dataset Loaded:", df.shape)

# ----------------------------
# Feature Selection (NO LEAKAGE)
# ----------------------------
features = [
    'amount',
    'hour',
    'day',
    'month',
    'day_of_week',
    'is_weekend',
    'night_transaction',
    'high_amount_flag',
    'user_transaction_count',
    'merchant_frequency',
    'device_frequency',
    'avg_user_spend',
    'amount_deviation'
]

target = "is_fraud"

X = df[features]
y = df[target]

# ----------------------------
# Train-Test Split
# ----------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# ----------------------------
# Scaling
# ----------------------------
scaler = StandardScaler()

X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# ----------------------------
# Model Training
# ----------------------------
model = XGBClassifier(
    n_estimators=150,
    learning_rate=0.1,
    max_depth=5,
    subsample=0.8,
    colsample_bytree=0.8,
    random_state=42,
    eval_metric="logloss"
)

model.fit(X_train_scaled, y_train)

# ----------------------------
# Predictions
# ----------------------------
y_pred = model.predict(X_test_scaled)
y_prob = model.predict_proba(X_test_scaled)[:, 1]

# ----------------------------
# Evaluation
# ----------------------------
print("\n===== MODEL PERFORMANCE =====")

print("Accuracy:", accuracy_score(y_test, y_pred))
print("Precision:", precision_score(y_test, y_pred))
print("Recall:", recall_score(y_test, y_pred))
print("F1 Score:", f1_score(y_test, y_pred))
print("ROC AUC:", roc_auc_score(y_test, y_prob))

# ----------------------------
# Save Model
# ----------------------------
os.makedirs("models", exist_ok=True)

joblib.dump(model, "C:/Users/HP/Desktop/Financial-Fraud-Intelligence-Engine/models/Fraud_model.pkl")
joblib.dump(scaler, "C:/Users/HP/Desktop/Financial-Fraud-Intelligence-Engine/models/Scaler.pkl")

print("\nModel and Scaler saved successfully!")