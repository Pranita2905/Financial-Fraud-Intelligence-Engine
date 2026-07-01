import numpy as np
import joblib
import pandas as pd

# ----------------------------
# Load Model + Scaler
# ----------------------------
MODEL_PATH = "models/fraud_model.pkl"
SCALER_PATH = "models/scaler.pkl"

model = joblib.load(MODEL_PATH)
scaler = joblib.load(SCALER_PATH)

print("Model and Scaler loaded successfully")

# ----------------------------
# Feature Order (must match training)
# ----------------------------
FEATURES = [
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

# ----------------------------
# Risk Mapping
# ----------------------------
def get_risk_level(prob):
    if prob < 0.3:
        return "LOW"
    elif prob < 0.6:
        return "MEDIUM"
    elif prob < 0.8:
        return "HIGH"
    else:
        return "CRITICAL"

# ----------------------------
# Prediction Function
# ----------------------------
def predict_fraud(transaction_dict):

    """
    transaction_dict = {
        'amount': 5000,
        'hour': 14,
        'day': 12,
        'month': 6,
        'day_of_week': 2,
        'is_weekend': 0,
        'night_transaction': 0,
        'high_amount_flag': 0,
        'user_transaction_count': 10,
        'merchant_frequency': 200,
        'device_frequency': 3,
        'avg_user_spend': 3000,
        'amount_deviation': 2000
    }
    """

    # Convert to DataFrame
    df = pd.DataFrame([transaction_dict])[FEATURES]

    # Scale
    df_scaled = scaler.transform(df)

    # Predict
    prob = model.predict_proba(df_scaled)[0][1]
    pred = model.predict(df_scaled)[0]

    # Risk level
    risk = get_risk_level(prob)

    return {
        "fraud_probability": float(prob),
        "fraud_prediction": int(pred),
        "risk_level": risk
    }

# ----------------------------
# Example Test
# ----------------------------
if __name__ == "__main__":

    sample_transaction = {
        'amount': 75000,
        'hour': 23,
        'day': 10,
        'month': 6,
        'day_of_week': 5,
        'is_weekend': 1,
        'night_transaction': 1,
        'high_amount_flag': 1,
        'user_transaction_count': 2,
        'merchant_frequency': 50,
        'device_frequency': 10,
        'avg_user_spend': 5000,
        'amount_deviation': 70000
    }

    result = predict_fraud(sample_transaction)

    print("\n=== FRAUD PREDICTION RESULT ===")
    print(result)