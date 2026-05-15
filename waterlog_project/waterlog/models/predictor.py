"""
Prediction engine: loads trained models, runs ensemble prediction,
returns risk probability and level for each zone.
"""
import os, sys, math, random, joblib
import numpy as np
from datetime import datetime

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from data.bengaluru_zones import get_risk_info

MODELS_DIR = os.path.dirname(__file__)
_rf = _xgb = _scaler = _features = None

def load_models():
    global _rf, _xgb, _scaler, _features
    try:
        _rf       = joblib.load(os.path.join(MODELS_DIR, "rf_model.pkl"))
        _xgb      = joblib.load(os.path.join(MODELS_DIR, "xgb_model.pkl"))
        _scaler   = joblib.load(os.path.join(MODELS_DIR, "scaler.pkl"))
        _features = joblib.load(os.path.join(MODELS_DIR, "features.pkl"))
        return True
    except Exception as e:
        print(f"Model load error: {e}")
        return False

def models_ready():
    return all([_rf, _xgb, _scaler, _features])

def predict_zone(sensor_data):
    """Given sensor reading dict, return ensemble flood probability."""
    if not models_ready():
        load_models()
    if not models_ready():
        # Heuristic fallback
        r = sensor_data.get("rainfall_mm", 0)
        d = sensor_data.get("drainage_score", 0.5)
        return min(1.0, (r / 30) * (1 - d))

    now = datetime.now()
    feat = [
        sensor_data.get("rainfall_mm", 0),
        sensor_data.get("rainfall_mm", 0) * 2.5,   # approx 3h accumulation
        sensor_data.get("rainfall_mm", 0) * 8.0,   # approx 24h accumulation
        sensor_data.get("humidity", 80),
        sensor_data.get("temperature", 26),
        sensor_data.get("wind_speed", 3),
        sensor_data.get("pressure", 1010),
        sensor_data.get("water_level_cm", 0),
        sensor_data.get("elevation", 900),
        sensor_data.get("drainage_score", 0.4),
        now.hour,
        now.month,
    ]
    import pandas as pd; X = _scaler.transform(pd.DataFrame([feat], columns=_features))
    prob_rf  = _rf.predict_proba(X)[0][1]
    prob_xgb = _xgb.predict_proba(X)[0][1]
    # Ensemble: weighted average
    ensemble_prob = 0.5 * prob_rf + 0.5 * prob_xgb
    return round(float(ensemble_prob), 4)

def predict_all_zones(sensor_readings):
    """Predict for all zones, return enriched results."""
    results = []
    for reading in sensor_readings:
        prob = predict_zone(reading)
        risk = get_risk_info(prob)
        results.append({
            **reading,
            "flood_probability": prob,
            "risk_level": risk["level"],
            "risk_color": risk["color"],
            "alert": prob >= 0.60,
        })
    return results
