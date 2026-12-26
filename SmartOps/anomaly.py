import pandas as pd
from sklearn.ensemble import IsolationForest

FEATURES = ["cpu", "ram", "disk"]

def detect_anomaly(metrics, history):
    """
    Detect unusual system usage.
    Uses simple safety thresholds until enough real historical samples exist.
    With 30+ previous samples, it also checks an IsolationForest model trained
    on those real samples. This is a starter/demo detector, not a production
    incident-prediction model.
    """
    reasons = []
    if metrics["cpu"] >= 90:
        reasons.append(f"High CPU usage ({metrics['cpu']:.1f}%)")
    if metrics["ram"] >= 90:
        reasons.append(f"High RAM usage ({metrics['ram']:.1f}%)")
    if metrics["disk"] >= 95:
        reasons.append(f"High disk usage ({metrics['disk']:.1f}%)")

    model_result = "Not enough history for ML model"
    score = None

    if history is not None and len(history) >= 30:
        train = history[FEATURES].dropna()
        if len(train) >= 30:
            model = IsolationForest(
                n_estimators=100,
                contamination=0.05,
                random_state=42
            )
            model.fit(train)
            prediction = model.predict(
                pd.DataFrame([{k: metrics[k] for k in FEATURES}])
            )[0]
            score = float(model.decision_function(
                pd.DataFrame([{k: metrics[k] for k in FEATURES}])
            )[0])
            model_result = "Anomaly" if prediction == -1 else "Normal"
            if prediction == -1:
                reasons.append("IsolationForest identified an unusual pattern")

    return {
        "is_anomaly": bool(reasons),
        "status": "ANOMALY" if reasons else "NORMAL",
        "reasons": reasons,
        "model_result": model_result,
        "score": score,
    }
