"""
Real-time data pipeline:
  - Tries OpenWeatherMap API for live rainfall/weather
  - Falls back to mock simulation if API unavailable
  - Fetches latest Sentinel-2 tile URL via Google Earth Engine (or mock tile)
"""
import os, requests, random
from datetime import datetime
from data.bengaluru_zones import BENGALURU_ZONES, simulate_sensor_reading

OWM_API_KEY = os.getenv("OPENWEATHERMAP_API_KEY", "")
GEE_TOKEN   = os.getenv("GEE_TOKEN", "")

# Bengaluru city centre
BLAT, BLON = 12.9716, 77.5946

def fetch_owm_weather():
    """Fetch current weather from OpenWeatherMap for Bengaluru."""
    if not OWM_API_KEY:
        return None
    try:
        url = (f"https://api.openweathermap.org/data/2.5/weather"
               f"?lat={BLAT}&lon={BLON}&appid={OWM_API_KEY}&units=metric")
        r = requests.get(url, timeout=5)
        r.raise_for_status()
        d = r.json()
        return {
            "rainfall_mm":    d.get("rain", {}).get("1h", 0),
            "temperature_c":  d["main"]["temp"],
            "humidity_pct":   d["main"]["humidity"],
            "description":    d["weather"][0]["description"],
            "source":         "OpenWeatherMap",
        }
    except Exception as e:
        print(f"[Pipeline] OWM API failed: {e} — using mock data")
        return None

def mock_weather(intensity="moderate"):
    """Generate realistic mock weather for Bengaluru."""
    intensities = {
        "clear":    (0,   2,   65, 28),
        "light":    (2,   10,  75, 24),
        "moderate": (10,  30,  85, 22),
        "heavy":    (30,  80,  92, 20),
        "extreme":  (80,  120, 97, 18),
    }
    lo, hi, hum, temp = intensities.get(intensity, intensities["moderate"])
    rainfall = random.uniform(lo, hi)
    month = datetime.utcnow().month
    if month in [6, 7, 8, 9]:   # monsoon boost
        rainfall *= 1.6
    return {
        "rainfall_mm":   round(rainfall, 2),
        "temperature_c": round(temp + random.gauss(0, 1), 1),
        "humidity_pct":  round(min(100, hum + random.gauss(0, 3)), 1),
        "description":   f"simulated {intensity} rain",
        "source":        "Mock",
    }

def get_weather(intensity="moderate"):
    """Returns live weather dict; falls back to mock."""
    return fetch_owm_weather() or mock_weather(intensity)

def get_all_sensor_readings(weather=None):
    """Collect sensor readings for all 20 zones."""
    if weather is None:
        weather = get_weather()
    readings = []
    for zone in BENGALURU_ZONES:
        r = simulate_sensor_reading(zone, base_rainfall=weather["rainfall_mm"])
        r.update({
            "temperature_c": weather["temperature_c"] + random.gauss(0, 0.5),
            "humidity_pct":  weather["humidity_pct"]  + random.gauss(0, 1),
            "weather_source": weather["source"],
        })
        readings.append(r)
    return readings

# ── Satellite Imagery ──────────────────────────────────────────────────────────

SENTINEL_TILE_MOCK = (
    "https://earthengine.googleapis.com/v1/projects/earthengine-legacy/"
    "thumbnails/S2_SR_HARMONIZED-20240815"   # illustrative placeholder
)

# Curated public WMS tile URLs for Bengaluru (Sentinel-2 True Colour via Copernicus)
PUBLIC_SATELLITE_TILES = [
    {
        "label": "Sentinel-2 True Colour (2024)",
        "url":   "https://tiles.maps.eox.at/wms?service=WMS&request=GetMap"
                 "&layers=s2cloudless-2020&styles=&format=image/png"
                 "&transparent=true&version=1.1.1&width=256&height=256"
                 "&srs=EPSG:3857",
        "type":  "WMS",
        "attribution": "Sentinel-2 cloudless by EOX IT Services"
    },
    {
        "label": "OpenStreetMap (fallback)",
        "url":   "https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png",
        "type":  "XYZ",
        "attribution": "© OpenStreetMap contributors"
    }
]

def get_satellite_tile_info():
    """Return satellite tile layer config for Leaflet."""
    return PUBLIC_SATELLITE_TILES

def fetch_ndwi_mock(zone):
    """
    Simulate NDWI (Normalized Difference Water Index) for a zone.
    Real implementation would call GEE Python API.
    NDWI > 0 indicates water presence.
    """
    base = -0.3 + (35 - zone["drainage_cap"]) * 0.01
    noise = random.gauss(0, 0.05)
    return round(min(1.0, max(-1.0, base + noise)), 3)
