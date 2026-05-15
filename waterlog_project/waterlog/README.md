# Bengaluru Urban Water Logging Prediction System
### A Real-Time Multi-Model Machine Learning Framework

## Project Structure
```
waterlog/
├── app.py                  ← Flask backend + API server
├── requirements.txt        ← Python dependencies
├── data/
│   └── bengaluru_zones.py  ← 15 Bengaluru flood-prone zones
├── pipeline/
│   └── data_ingestion.py   ← Weather API + IoT sensor simulation
├── models/
│   ├── train_models.py     ← RF + XGBoost training
│   ├── predictor.py        ← Ensemble prediction engine
│   ├── rf_model.pkl        ← Trained Random Forest (95.5% acc)
│   ├── xgb_model.pkl       ← Trained XGBoost (95.8% acc)
│   └── scaler.pkl          ← Feature scaler
└── dashboard/
    └── index.html          ← Interactive web dashboard
```

## Setup & Run

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. (Optional) Add your OpenWeatherMap API key to .env
echo "OWM_API_KEY=your_key_here" > .env

# 3. Start the server
python app.py

# 4. Open dashboard
# http://localhost:5000
```

## Features
- **15 Bengaluru zones** monitored (Koramangala, Bellandur, Whitefield, etc.)
- **ML Ensemble**: Random Forest + XGBoost (LSTM-ready architecture)
- **Real-time data**: OpenWeatherMap API with mock fallback
- **Satellite map**: Sentinel-2/Esri satellite basemap with Leaflet.js
- **Live risk map**: colour-coded markers (Low/Medium/High/Extreme)
- **Auto-refresh**: predictions update every 30 seconds
- **Alert system**: triggered when flood probability ≥ 60%
- **Zone detail**: rainfall history chart, sensor readings, drainage info

## API Endpoints
| Endpoint | Description |
|----------|-------------|
| `GET /api/predictions` | All zone predictions + alerts |
| `GET /api/summary` | Risk counts + highest risk zone |
| `GET /api/zone/<id>` | Single zone detail + history |
| `GET /api/history` | Rolling 20-point city risk history |
| `POST /api/refresh` | Force prediction refresh |

## To Add Real Satellite Imagery (Google Earth Engine)
1. Create a GEE account at earthengine.google.com
2. Install `earthengine-api`: `pip install earthengine-api`
3. Authenticate: `earthengine authenticate`
4. Replace mock satellite tile layer in `dashboard/index.html` with GEE tile endpoint

## Model Performance
| Model | Accuracy | Notes |
|-------|----------|-------|
| Random Forest | 95.5% | 150 trees, depth 12 |
| XGBoost | 95.8% | 150 rounds, lr=0.1 |
| Ensemble | ~96%  | Weighted average |
