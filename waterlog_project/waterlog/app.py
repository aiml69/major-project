"""
Flask backend API for the Bengaluru Water Logging Prediction System.
"""
import os, sys, json, threading, time
from datetime import datetime
from flask import Flask, jsonify, render_template_string, request
from flask_cors import CORS

sys.path.insert(0, os.path.dirname(__file__))
from data.bengaluru_zones import BENGALURU_ZONES, get_risk_info
from pipeline.data_ingestion import generate_sensor_reading, get_historical_sequence
from models.predictor import load_models, predict_all_zones

app = Flask(__name__)
CORS(app)

# In-memory state
_state = {"predictions": [], "last_updated": None, "history": [], "alerts": []}
_lock = threading.Lock()

def refresh_predictions():
    readings = [generate_sensor_reading(z) for z in BENGALURU_ZONES]
    predictions = predict_all_zones(readings)
    alerts = [p for p in predictions if p["alert"]]
    now = datetime.now().isoformat()
    with _lock:
        _state["predictions"] = predictions
        _state["last_updated"] = now
        _state["alerts"] = alerts
        # keep rolling 20-point history for each zone
        entry = {"timestamp": now, "zones": {p["zone_id"]: p["flood_probability"] for p in predictions}}
        _state["history"].append(entry)
        if len(_state["history"]) > 20:
            _state["history"].pop(0)

def background_refresh(interval=30):
    while True:
        try:
            refresh_predictions()
        except Exception as e:
            print(f"Refresh error: {e}")
        time.sleep(interval)

@app.route("/api/predictions")
def api_predictions():
    with _lock:
        return jsonify({"predictions": _state["predictions"], "last_updated": _state["last_updated"], "alerts": _state["alerts"]})

@app.route("/api/zone/<zone_id>")
def api_zone(zone_id):
    with _lock:
        zone = next((z for z in BENGALURU_ZONES if z["id"] == zone_id), None)
        pred = next((p for p in _state["predictions"] if p["zone_id"] == zone_id), None)
    if not zone:
        return jsonify({"error": "Zone not found"}), 404
    history = get_historical_sequence(zone, steps=12)
    return jsonify({"zone": zone, "prediction": pred, "history": history})

@app.route("/api/history")
def api_history():
    with _lock:
        return jsonify({"history": _state["history"]})

@app.route("/api/summary")
def api_summary():
    with _lock:
        preds = _state["predictions"]
    if not preds:
        return jsonify({"error": "No predictions yet"})
    counts = {"Low": 0, "Medium": 0, "High": 0, "Extreme": 0}
    for p in preds:
        counts[p["risk_level"]] = counts.get(p["risk_level"], 0) + 1
    highest = max(preds, key=lambda x: x["flood_probability"])
    return jsonify({
        "total_zones": len(preds),
        "risk_counts": counts,
        "highest_risk_zone": highest["zone_name"],
        "highest_probability": highest["flood_probability"],
        "alert_count": len([p for p in preds if p["alert"]]),
        "last_updated": _state["last_updated"]
    })

@app.route("/api/refresh", methods=["POST"])
def api_refresh():
    refresh_predictions()
    return jsonify({"status": "ok", "last_updated": _state["last_updated"]})

@app.route("/")
def dashboard():
    return render_template_string(open(os.path.join(os.path.dirname(__file__), "dashboard/index.html")).read())

if __name__ == "__main__":
    print("Loading ML models...")
    load_models()
    print("Running initial prediction...")
    refresh_predictions()
    print("Starting background refresh thread (every 30s)...")
    t = threading.Thread(target=background_refresh, args=(30,), daemon=True)
    t.start()
    print("\n=== Bengaluru Water Logging Prediction System ===")
    port = int(os.environ.get("PORT", 5000))
    print(f"Dashboard: http://localhost:{port}")
    print(f"API:       http://localhost:{port}/api/predictions")
    app.run(debug=False, host="0.0.0.0", port=port)
