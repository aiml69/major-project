# Quick Start Guide - Bengaluru Water Logging System

Get your flood prediction system running in **5 minutes**!

## Option A: Run Locally (Python)

```bash
# 1. Navigate to project
cd waterlog_project/waterlog

# 2. Create virtual environment
python3 -m venv venv
source venv/bin/activate  # macOS/Linux
# OR on Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Start server
python app.py

# 5. Open browser
# http://localhost:5000
```

**Expected output:**
```
Loading ML models...
Running initial prediction...
Starting background refresh thread...
=== Bengaluru Water Logging Prediction System ===
Dashboard: http://localhost:5000
API:       http://localhost:5000/api/predictions
 * Running on http://0.0.0.0:5000
```

## Option B: Run with Docker

```bash
# 1. Navigate to project
cd waterlog_project/waterlog

# 2. Start with docker-compose
docker-compose up -d

# 3. View logs
docker-compose logs -f

# 4. Open browser
# http://localhost:5000

# 5. Stop when done
docker-compose down
```

## Option C: Deploy to Railway (Cloud)

**⭐ Recommended for production**

1. **Push to GitHub** (if not already done):
   ```bash
   cd /vercel/share/v0-project
   git push origin main
   ```

2. **Go to Railway**: https://railway.app/dashboard

3. **Create New Project** → "Deploy from GitHub"

4. **Select your repository** and branch (main)

5. **Add Environment Variables**:
   - FLASK_ENV=production
   - FLASK_DEBUG=false
   - (Optional) OWM_API_KEY=your_api_key

6. **Wait for deployment** (2-5 minutes)

7. **Access your app**: https://your-app-name.up.railway.app

**See DEPLOYMENT_GUIDE.md for detailed instructions**

---

## Test the API

### Dashboard
```bash
curl http://localhost:5000
# Returns HTML dashboard
```

### Get Predictions for All Zones
```bash
curl http://localhost:5000/api/predictions | python -m json.tool
```

### Get Summary
```bash
curl http://localhost:5000/api/summary | python -m json.tool
```

**Expected response:**
```json
{
  "total_zones": 15,
  "risk_counts": {
    "Low": 15,
    "Medium": 0,
    "High": 0,
    "Extreme": 0
  },
  "highest_risk_zone": "Sarjapur Road",
  "highest_probability": 0.248,
  "alert_count": 0,
  "last_updated": "2026-05-15T10:25:57"
}
```

### Get Single Zone Detail
```bash
curl http://localhost:5000/api/zone/z01 | python -m json.tool
```

### Refresh Predictions
```bash
curl -X POST http://localhost:5000/api/refresh
```

---

## Monitored Zones

The system monitors 15 Bengaluru flood-prone areas:

```
z01  Koramangala        z09  Hebbal
z02  Bellandur          z10  KR Puram
z03  HSR Layout         z11  Rajajinagar
z04  Marathahalli       z12  Yelahanka
z05  Indiranagar        z13  Sarjapur Road
z06  Whitefield         z14  Jayanagar
z07  Electronic City    z15  Bommanahalli
z08  Banashankari
```

---

## Dashboard Features

Once running, the dashboard shows:

- 🗺️ **Interactive Map**: Real-time risk markers on satellite/street maps
- 📊 **Risk Distribution**: Low/Medium/High/Extreme risk counts
- 🔔 **Active Alerts**: Zones with ≥60% flood probability
- 📈 **Charts**: 24-hour rainfall and trend analysis
- 🌡️ **Zone Details**: Temperature, humidity, drainage, elevation
- 🔄 **Auto-refresh**: Updates every 30 seconds

---

## Configuration

### Optional: Add Real Weather Data

Get a free API key from OpenWeatherMap:

1. Visit https://openweathermap.org/api
2. Sign up (free tier)
3. Get your API key

**Local setup:**
```bash
# Create .env file
echo "OWM_API_KEY=your_key_here" > .env

# Start server (uses real weather)
python app.py
```

**Railway setup:**
1. In Railway dashboard, add variable: `OWM_API_KEY=your_key_here`
2. Deploy
3. App will use real weather data

Without API key, system uses realistic **mock monsoon data**.

---

## File Structure

```
waterlog_project/waterlog/
├── app.py                 # Flask API + server
├── requirements.txt       # Python dependencies
├── Dockerfile             # Docker image
├── docker-compose.yml     # Docker compose config
├── Procfile               # Gunicorn config for Railway
├── railway.json           # Railway deployment config
├── dashboard/index.html   # Interactive web interface
├── data/
│   └── bengaluru_zones.py # 15 monitored zones
├── pipeline/
│   └── data_ingestion.py  # Weather + sensor data
└── models/
    ├── rf_model.pkl       # Random Forest (95.5% accuracy)
    ├── xgb_model.pkl      # XGBoost (95.8% accuracy)
    ├── scaler.pkl         # Feature scaler
    └── features.pkl       # Feature names
```

---

## API Endpoints

| Endpoint | Method | Returns |
|----------|--------|---------|
| `/` | GET | Dashboard HTML |
| `/api/predictions` | GET | All 15 zones with predictions |
| `/api/summary` | GET | Risk distribution summary |
| `/api/zone/<id>` | GET | Single zone detail + history |
| `/api/history` | GET | 20-point risk history |
| `/api/refresh` | POST | Force prediction update |

---

## ML Models

The system uses **ensemble prediction**:

- **Random Forest**: 95.5% accuracy, 150 trees
- **XGBoost**: 95.8% accuracy, 150 rounds
- **Ensemble**: ~96% accuracy (weighted average)

Features used:
- Rainfall, humidity, temperature, wind speed, pressure
- Water level, elevation, drainage score
- Time features (hour, month)

---

## Troubleshooting

### Port Already in Use
```bash
# Kill process on port 5000
lsof -i :5000
kill -9 <PID>

# Or use different port
python app.py --port 8000
```

### Models Not Found
```bash
# Ensure models directory exists
ls -la models/

# Retrain if needed
python models/train_models.py
```

### Dashboard Not Loading
```bash
# Check logs
tail -f /tmp/flask.log  # or check Docker logs

# Verify server is running
curl http://localhost:5000/api/summary
```

### Permission Denied
```bash
# Make scripts executable
chmod +x run.sh setup.sh

# Or run with python directly
python app.py
```

---

## Next Steps

1. ✅ **Run locally** - Verify everything works
2. ✅ **Test API** - All endpoints responding
3. ✅ **Deploy to Railway** - Go live (see DEPLOYMENT_GUIDE.md)
4. ✅ **Set custom domain** - Use your own URL
5. ✅ **Monitor & scale** - Track usage and upgrade as needed

---

## Documentation

- **Full Deployment Guide**: [DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md)
- **Railway Guide**: [waterlog_project/waterlog/RAILWAY_DEPLOY.md](waterlog_project/waterlog/RAILWAY_DEPLOY.md)
- **Project README**: [waterlog_project/waterlog/README.md](waterlog_project/waterlog/README.md)
- **Implementation Summary**: [IMPLEMENTATION_SUMMARY.md](IMPLEMENTATION_SUMMARY.md)

---

## Support

For issues:
1. Check the troubleshooting section above
2. Review logs: `curl http://localhost:5000/api/summary`
3. Check documentation files
4. Railway support: https://docs.railway.app

---

**Ready?** Start with Option A (local) or jump to Option C (production)! 🚀
