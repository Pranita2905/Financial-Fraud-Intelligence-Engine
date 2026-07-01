import numpy as np

# ----------------------------
# Risk Scoring Engine
# ----------------------------

def calculate_risk_score(
    ml_prob,
    anomaly_score,
    graph_score
):
    """
    Combines multiple fraud signals into final risk score
    """

    # Weighted scoring (fintech standard approach)
    risk_score = (
        0.5 * ml_prob +
        0.3 * anomaly_score +
        0.2 * graph_score
    )

    return round(risk_score * 100, 2)


# ----------------------------
# Risk Classification
# ----------------------------

def get_decision(risk_score):

    if risk_score < 30:
        return "SAFE"
    elif risk_score < 60:
        return "REVIEW"
    elif risk_score < 85:
        return "HIGH RISK"
    else:
        return "BLOCK"


# ----------------------------
# Full Pipeline Function
# ----------------------------

def get_final_risk(
    ml_prob,
    anomaly_score,
    graph_score
):

    risk_score = calculate_risk_score(
        ml_prob,
        anomaly_score,
        graph_score
    )

    decision = get_decision(risk_score)

    return {
        "risk_score": risk_score,
        "decision": decision,
        "ml_prob": ml_prob,
        "anomaly_score": anomaly_score,
        "graph_score": graph_score
    }


# ----------------------------
# Example Test
# ----------------------------

if __name__ == "__main__":

    # Example outputs from your system
    ml_prob = 0.85
    anomaly_score = 0.70
    graph_score = 0.60

    result = get_final_risk(
        ml_prob,
        anomaly_score,
        graph_score
    )

    print("\n=== FINAL FRAUD RISK REPORT ===")
    print(result)