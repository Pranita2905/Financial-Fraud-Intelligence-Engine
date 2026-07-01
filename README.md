# 💳 Financial Fraud Intelligence Engine

## 🚀 Overview

The **Financial Fraud Intelligence Engine** is an end-to-end machine learning and analytics platform designed to detect fraudulent financial transactions in real time. The system combines supervised machine learning, anomaly detection, graph-based fraud analysis, and risk scoring to identify suspicious activities and support fraud investigation workflows.

This project simulates how modern fintech companies, banks, and payment gateways build fraud detection systems using multiple intelligence layers.

### 🌐 Live Application
[https://financial-fraud-intelligence-engine-jgizzufbomgeci32x2l4hv.streamlit.app/](https://financial-fraud-intelligence-engine-jgizzufbomgeci32x2l4hv.streamlit.app)

---

## 🎯 Project Objectives
* Detect fraudulent transactions using machine learning models.
* Identify anomalous transaction patterns.
* Analyze fraud networks using graph analytics.
* Calculate transaction risk scores.
* Provide an interactive dashboard for fraud monitoring.
* Simulate a real-world fintech fraud intelligence system.

---

## 🏗️ System Architecture
```
Transaction Data
        ↓
Feature Engineering
        ↓
Machine Learning Model
        ↓
Anomaly Detection Engine
        ↓
Graph Fraud Detection
        ↓
Risk Scoring Engine
        ↓
Fraud Intelligence Dashboard
```

---

## 📂 Project Structure

```
Financial-Fraud-Intelligence-Engine/
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── synthetic_transactions.csv
│
├── notebooks/
│   ├── 01_EDA.ipynb
│   ├── 02_Feature_Engineering.ipynb
│   ├── 03_ML_Model.ipynb
│   ├── 04_Anomaly_Detection.ipynb
│   └── 05_Graph_Analysis.ipynb
│
├── src/
│   ├── data_generation/
│   ├── ml_models/
│   ├── anomaly_detection/
│   ├── graph_detection/
│   ├── risk_engine/
│   └── dashboard/
│
├── models/
├── reports/
├── requirements.txt
└── README.md
```

---

## 📊 Dataset
The project uses a synthetic financial transaction dataset containing:
* Transaction amount
* Transaction timestamp
* User information
* Merchant information
* Device information
* Behavioral features
* Fraud labels

Dataset size:
* Total transactions: 50,000+
* Fraud cases: ~2,500
* Features: 25+

---

## 🔍 Exploratory Data Analysis

Performed:
* Fraud distribution analysis
* Transaction amount analysis
* Time-based transaction analysis
* User behavioral analysis
* Correlation analysis
* Fraud pattern identification

---

## ⚙️ Feature Engineering

Created advanced fraud detection features including:
* Amount deviation
* User transaction frequency
* Merchant transaction frequency
* Device frequency
* Night transaction flag
* Weekend transaction flag
* High-value transaction indicator
* Historical spending behavior

---

## 🤖 Machine Learning Model

### Model Used
* Random Forest Classifier

### Workflow
* Data preprocessing
* Feature scaling
* Model training
* Hyperparameter tuning
* Model evaluation

### Evaluation Metrics
* Accuracy
* Precision
* Recall
* F1 Score
* ROC-AUC Score
* Confusion Matrix

---

## 🚨 Anomaly Detection

Implemented anomaly detection using:
* Isolation Forest

Capabilities:
* Detect unusual transaction patterns
* Identify unknown fraud behaviors
* Detect outlier transactions

---

## 🕸️ Graph-Based Fraud Detection

Implemented graph analytics using:
* NetworkX

Fraud network analysis includes:
* User-Merchant relationships
* Device sharing patterns
* Suspicious transaction clusters
* Fraud ring detection

---

## 📈 Risk Scoring Engine

The risk engine combines multiple fraud signals:
| Component      | Weight |
| -------------- | ------ |
| ML Probability | 50%    |
| Anomaly Score  | 30%    |
| Graph Score    | 20%    |

Risk categories:
* 🟢 SAFE
* 🟡 REVIEW
* 🟠 HIGH RISK
* 🔴 BLOCK

---

## 💻 Interactive Dashboard

Features:
* Real-time fraud prediction
* Risk score visualization
* Fraud probability analysis
* Alert system
* Transaction monitoring
* Risk component breakdown
* Interactive visualizations

---

## 🛠️ Technologies Used

### Programming
* Python

### Data Analysis
* Pandas
* NumPy

### Machine Learning
* Scikit-learn
* XGBoost

### Visualization
* Plotly
* Matplotlib
* Seaborn

### Graph Analytics
* NetworkX

### Deployment
* Streamlit

### Model Persistence
* Joblib

---

## 🚀 Installation

```bash
git clone https://github.com/Pranita2905/Financial-Fraud-Intelligence-Engine.git
cd Financial-Fraud-Intelligence-Engine
pip install -r requirements.txt
streamlit run src/dashboard/app.py
```

---

## 📊 Example Output

```python
{
    "fraud_probability": 0.99,
    "anomaly_score": 0.70,
    "graph_score": 0.60,
    "risk_score": 75.5,
    "decision": "HIGH RISK"
}
```

---

## 🎯 Key Features

✅ Real-time fraud prediction

✅ Machine learning classification

✅ Anomaly detection

✅ Graph fraud analysis

✅ Risk scoring engine

✅ Interactive dashboard

✅ End-to-end fintech workflow

---

## 💡 Future Enhancements

* Kafka streaming pipeline
* FastAPI backend
* SHAP model explainability
* Real-time fraud alerts
* Cloud deployment
* Authentication system
* Fraud investigation dashboard

---

## 👩‍💻 Author

**Pranita Mothe**
mothepranita@gmail.com
Aspiring Data Analyst | Machine Learning Enthusiast | Data Science Developer

---

## ⭐ If you found this project useful, consider giving it a star!
