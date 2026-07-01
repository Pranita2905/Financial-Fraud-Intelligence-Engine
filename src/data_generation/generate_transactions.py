import pandas as pd
import numpy as np
from faker import Faker
import random
from datetime import datetime, timedelta

fake = Faker()

# -------------------------
# Configuration
# -------------------------

NUM_TRANSACTIONS = 50000
FRAUD_RATIO = 0.05

users = [f"U{i}" for i in range(1000)]
merchants = [f"M{i}" for i in range(200)]
devices = [f"D{i}" for i in range(500)]

locations = [
    "Mumbai",
    "Delhi",
    "Pune",
    "Bangalore",
    "Hyderabad",
    "Chennai",
    "Kolkata"
]

payment_methods = [
    "Credit Card",
    "Debit Card",
    "UPI",
    "Net Banking"
]

transaction_types = [
    "Online",
    "POS",
    "ATM"
]

# -------------------------
# Generate Data
# -------------------------

data = []

for i in range(NUM_TRANSACTIONS):

    is_fraud = 1 if random.random() < FRAUD_RATIO else 0

    if is_fraud:
        amount = round(random.uniform(20000, 100000), 2)
    else:
        amount = round(random.uniform(100, 10000), 2)

    timestamp = fake.date_time_between(
        start_date="-180d",
        end_date="now"
    )

    row = {
        "transaction_id": f"TXN{i+1}",
        "user_id": random.choice(users),
        "merchant_id": random.choice(merchants),
        "amount": amount,
        "timestamp": timestamp,
        "device_id": random.choice(devices),
        "location": random.choice(locations),
        "payment_method": random.choice(payment_methods),
        "transaction_type": random.choice(transaction_types),
        "is_fraud": is_fraud
    }

    data.append(row)

df = pd.DataFrame(data)

# Save

df.to_csv(
    "C:/Users/HP/Desktop/Financial-Fraud-Intelligence-Engine/data/raw/synthetic_transactions.csv",
    index=False
)

print("Dataset Generated Successfully!")
print(df.shape)
print(df.head())