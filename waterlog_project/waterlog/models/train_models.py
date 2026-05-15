"""
Train Random Forest and XGBoost models on synthetic Bengaluru flood data.
LSTM is handled separately via Keras.
"""
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
import xgboost as xgb
import joblib, os, sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from data.bengaluru_zones import BENGALURU_ZONES

MODELS_DIR = os.path.dirname(__file__)

def generate_training_data(n_samples=8000):
    """Generate synthetic but realistic training data."""
    np.random.seed(42)
    records = []
    for _ in range(n_samples):
        zone = np.random.choice(BENGALURU_ZONES)
        hour = np.random.randint(0, 24)
        month = np.random.randint(6, 10)  # monsoon months
        rainfall_1h  = max(0, np.random.exponential(5) * (1 + 2 * (13 <= hour <= 20)))
        rainfall_3h  = rainfall_1h * np.random.uniform(2, 4)
        rainfall_24h = rainfall_3h * np.random.uniform(3, 8)
        humidity     = np.random.uniform(60, 100)
        temperature  = np.random.uniform(20, 32)
        wind_speed   = np.random.uniform(0, 15)
        pressure     = np.random.uniform(1000, 1020)
        water_level  = max(0, (rainfall_1h * (1 - zone["drainage_score"])) + np.random.normal(0, 0.5))
        elevation    = zone["elevation"] + np.random.normal(0, 5)
        drainage     = zone["drainage_score"]

        # Label: waterlogged if heavy rain + poor drainage + high water level
        score = (
            0.35 * min(rainfall_1h / 30, 1) +
            0.25 * min(rainfall_3h / 80, 1) +
            0.20 * (1 - drainage) +
            0.15 * min(water_level / 15, 1) +
            0.05 * (humidity / 100)
        )
        flooded = 1 if score + np.random.normal(0, 0.05) > 0.45 else 0

        records.append({
            "rainfall_1h": rainfall_1h, "rainfall_3h": rainfall_3h,
            "rainfall_24h": rainfall_24h, "humidity": humidity,
            "temperature": temperature, "wind_speed": wind_speed,
            "pressure": pressure, "water_level_cm": water_level,
            "elevation": elevation, "drainage_score": drainage,
            "hour": hour, "month": month, "flooded": flooded
        })
    return pd.DataFrame(records)

FEATURES = ["rainfall_1h","rainfall_3h","rainfall_24h","humidity",
            "temperature","wind_speed","pressure","water_level_cm",
            "elevation","drainage_score","hour","month"]

def train_and_save():
    print("Generating training data...")
    df = generate_training_data(8000)
    X, y = df[FEATURES], df["flooded"]
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # Scale
    scaler = StandardScaler()
    X_train_s = scaler.fit_transform(X_train)
    X_test_s  = scaler.transform(X_test)

    # Random Forest
    print("Training Random Forest...")
    rf = RandomForestClassifier(n_estimators=150, max_depth=12, random_state=42, n_jobs=-1)
    rf.fit(X_train_s, y_train)
    rf_acc = rf.score(X_test_s, y_test)
    print(f"  RF Accuracy: {rf_acc:.4f}")

    # XGBoost
    print("Training XGBoost...")
    xgb_model = xgb.XGBClassifier(n_estimators=150, max_depth=6, learning_rate=0.1,
                                   use_label_encoder=False, eval_metric="logloss",
                                   random_state=42, verbosity=0)
    xgb_model.fit(X_train_s, y_train)
    xgb_acc = xgb_model.score(X_test_s, y_test)
    print(f"  XGB Accuracy: {xgb_acc:.4f}")

    # Save
    joblib.dump(rf,        os.path.join(MODELS_DIR, "rf_model.pkl"))
    joblib.dump(xgb_model, os.path.join(MODELS_DIR, "xgb_model.pkl"))
    joblib.dump(scaler,    os.path.join(MODELS_DIR, "scaler.pkl"))
    joblib.dump(FEATURES,  os.path.join(MODELS_DIR, "features.pkl"))
    print(f"Models saved. RF={rf_acc:.3f}, XGB={xgb_acc:.3f}")
    return rf_acc, xgb_acc

if __name__ == "__main__":
    train_and_save()
