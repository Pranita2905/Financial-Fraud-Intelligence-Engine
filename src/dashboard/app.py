import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import sys
import os

# ----------------------------
# PATH FIX (IMPORTANT)
# ----------------------------
sys.path.append(
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "../")
    )
)

from ml_models.predict import predict_fraud
from risk_engine.risk_scoring import get_final_risk

# ----------------------------
# PAGE CONFIG
# ----------------------------
st.set_page_config(
    page_title="Fraud Intelligence Engine",
    layout="wide",
    page_icon="💳"
)

# ----------------------------
# HEADER
# ----------------------------
st.title("💳 Financial Fraud Intelligence Engine")
st.markdown("### Real-Time Fraud Detection • Risk Scoring • AI Monitoring System")

st.markdown("---")

# ----------------------------
# SIDEBAR INPUT
# ----------------------------
st.sidebar.header("Transaction Input Panel")

amount = st.sidebar.number_input("Amount", 100, 100000, 5000)
hour = st.sidebar.slider("Hour", 0, 23, 12)
day = st.sidebar.slider("Day", 1, 31, 15)
month = st.sidebar.slider("Month", 1, 12, 6)
day_of_week = st.sidebar.slider("Day of Week (0=Mon)", 0, 6, 2)

is_weekend = st.sidebar.selectbox("Is Weekend", [0, 1])
night_transaction = st.sidebar.selectbox("Night Transaction", [0, 1])
high_amount_flag = st.sidebar.selectbox("High Amount Flag", [0, 1])

user_transaction_count = st.sidebar.number_input("User Txn Count", 1, 500, 10)
merchant_frequency = st.sidebar.number_input("Merchant Frequency", 1, 1000, 50)
device_frequency = st.sidebar.number_input("Device Frequency", 1, 500, 5)

avg_user_spend = st.sidebar.number_input("Avg User Spend", 100, 100000, 3000)
amount_deviation = abs(amount - avg_user_spend)

# ----------------------------
# BUTTON
# ----------------------------
if st.button("🔍 Analyze Transaction"):

    # ----------------------------
    # INPUT DICTIONARY
    # ----------------------------
    transaction = {
        'amount': amount,
        'hour': hour,
        'day': day,
        'month': month,
        'day_of_week': day_of_week,
        'is_weekend': is_weekend,
        'night_transaction': night_transaction,
        'high_amount_flag': high_amount_flag,
        'user_transaction_count': user_transaction_count,
        'merchant_frequency': merchant_frequency,
        'device_frequency': device_frequency,
        'avg_user_spend': avg_user_spend,
        'amount_deviation': amount_deviation
    }

    # ----------------------------
    # ML PREDICTION
    # ----------------------------
    ml_result = predict_fraud(transaction)
    ml_prob = ml_result["fraud_probability"]

    # ----------------------------
    # ANOMALY + GRAPH (SIMPLIFIED LOGIC)
    # ----------------------------
    anomaly_score = 1 if ml_prob > 0.6 else 0.2
    graph_score = min(ml_prob + 0.1, 1)

    # ----------------------------
    # FINAL RISK ENGINE
    # ----------------------------
    final_result = get_final_risk(
        ml_prob,
        anomaly_score,
        graph_score
    )

    risk_score = final_result["risk_score"]
    decision = final_result["decision"]

    # ----------------------------
    # KPI SECTION
    # ----------------------------
    st.markdown("## 📊 Transaction Risk Summary")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("ML Fraud Probability", f"{ml_prob:.2f}")

    with col2:
        st.metric("Anomaly Score", anomaly_score)

    with col3:
        st.metric("Graph Score", graph_score)

    st.markdown("---")

    # ----------------------------
    # RISK GAUGE
    # ----------------------------
    st.markdown("## 🚨 Risk Score Meter")

    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=risk_score,
        title={'text': "Fraud Risk Score"},
        gauge={
            "axis": {"range": [0, 100]},
            "bar": {"color": "darkred"},
            "steps": [
                {"range": [0, 30], "color": "green"},
                {"range": [30, 60], "color": "yellow"},
                {"range": [60, 85], "color": "orange"},
                {"range": [85, 100], "color": "red"},
            ],
        }
    ))

    st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")

    # ----------------------------
    # DECISION PANEL
    # ----------------------------
    st.markdown("## ⚖️ Fraud Decision Engine")

    if decision == "SAFE":
        st.success(f"🟢 {decision} — Transaction Approved")
    elif decision == "REVIEW":
        st.warning(f"🟡 {decision} — Manual Review Required")
    elif decision == "HIGH RISK":
        st.error(f"🟠 {decision} — Suspicious Transaction")
    else:
        st.error(f"🔴 {decision} — BLOCKED Transaction")

    st.markdown("---")

    # ----------------------------
    # BREAKDOWN CHART
    # ----------------------------
    st.markdown("## 📈 Risk Component Breakdown")

    chart_df = pd.DataFrame({
        "Component": ["ML Model", "Anomaly Engine", "Graph Engine"],
        "Score": [ml_prob, anomaly_score, graph_score]
    })

    st.bar_chart(chart_df.set_index("Component"))

    # ----------------------------
    # ALERT SYSTEM
    # ----------------------------
    st.markdown("## 🚨 Alert System")

    if risk_score >= 85:
        st.error("🚨 CRITICAL FRAUD ALERT DETECTED!")
    elif risk_score >= 60:
        st.warning("⚠️ Suspicious Activity Detected")
    else:
        st.success("✔ No Risk Detected")