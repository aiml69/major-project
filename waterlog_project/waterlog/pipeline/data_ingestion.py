"""
Data ingestion pipeline - fetches real weather data from OpenWeatherMap,
falls back to realistic mock data if API unavailable.
"""
import os, random, math, time, requests
from datetime import datetime, timedelta

OWM_API_KEY = os.getenv("OWM_API_KEY", "")
BENGALURU_LAT, BENGALURU_LON = 12.9716, 77.5946

def fetch_weather_real(lat, lon):
    """Fetch from OpenWeatherMap API."""
    if not OWM_API_KEY:
        return None
    try:
        url = f"https://api.openweathermap.org/data/2.5/weather"
        r = requests.get(url, params={"lat": lat, "lon": lon, "appid": OWM_API_KEY, "units": "metric"}, timeout=5)
        if r.status_code == 200:
            d = r.json()
            return {
                "rainfall_mm": d.get("rain", {}).get("1h", 0.0),
                "temperature": d["main"]["temp"],
                "humidity": d["main"]["humidity"],
                "wind_speed": d["wind"]["speed"],
                "pressure": d["main"]["pressure"],
                "source": "OpenWeatherMap"
            }
    except Exception:
        pass
    return None

def fetch_weather_mock(zone_id=None):
    """Generate realistic mock weather data for Bengaluru monsoon season."""
    hour = datetime.now().hour
    # Bengaluru monsoon pattern: heavy rain 14:00-20:00
    base_rain = 2.0 + 18.0 * math.exp(-0.5 * ((hour - 16) / 3) ** 2)
    noise = random.gauss(0, 1.5)
    rainfall = max(0, base_rain + noise)
    # Zones with poor drainage get higher effective rainfall
    zone_factor = {"z02": 1.4, "z06": 1.3, "z10": 1.5, "z13": 1.35}.get(zone_id, 1.0)
    return {
        "rainfall_mm": round(rainfall * zone_factor, 2),
        "temperature": round(random.uniform(22, 30), 1),
        "humidity": round(random.uniform(70, 95), 1),
        "wind_speed": round(random.uniform(1, 8), 1),
        "pressure": round(random.uniform(1005, 1015), 1),
        "source": "mock"
    }

def get_weather(lat, lon, zone_id=None):
    real = fetch_weather_real(lat, lon)
    if real:
        return real
    return fetch_weather_mock(zone_id)

def generate_sensor_reading(zone):
    """Simulate IoT water-level sensor at a zone."""
    weather = get_weather(zone["lat"], zone["lon"], zone["id"])
    rainfall = weather["rainfall_mm"]
    # Water level rises with rainfall, inversely with drainage score
    water_level = max(0, (rainfall * (1 - zone["drainage_score"])) + random.gauss(0, 0.5))
    return {
        "zone_id": zone["id"],
        "zone_name": zone["name"],
        "timestamp": datetime.now().isoformat(),
        "rainfall_mm": weather["rainfall_mm"],
        "temperature": weather["temperature"],
        "humidity": weather["humidity"],
        "wind_speed": weather["wind_speed"],
        "pressure": weather["pressure"],
        "water_level_cm": round(water_level, 2),
        "drainage_score": zone["drainage_score"],
        "elevation": zone["elevation"],
        "data_source": weather["source"]
    }

def get_historical_sequence(zone, steps=24):
    """Generate 24-hour historical sequence for LSTM input."""
    sequence = []
    now = datetime.now()
    for i in range(steps, 0, -1):
        t = now - timedelta(hours=i)
        hour = t.hour
        base_rain = 2.0 + 18.0 * math.exp(-0.5 * ((hour - 16) / 3) ** 2)
        rain = max(0, base_rain + random.gauss(0, 1.5))
        sequence.append({
            "hour": hour,
            "rainfall_mm": round(rain, 2),
            "humidity": round(random.uniform(70, 95), 1),
            "temperature": round(random.uniform(22, 30), 1),
            "water_level_cm": round(rain * (1 - zone["drainage_score"]), 2),
        })
    return sequence
