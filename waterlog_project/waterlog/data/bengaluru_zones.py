"""
Bengaluru flood-prone zones with coordinates, elevation, drainage score.
"""

BENGALURU_ZONES = [
    {"id": "z01", "name": "Koramangala",    "lat": 12.9352, "lon": 77.6245, "elevation": 900, "drainage_score": 0.35, "area_sqkm": 3.1},
    {"id": "z02", "name": "Bellandur",      "lat": 12.9257, "lon": 77.6760, "elevation": 895, "drainage_score": 0.25, "area_sqkm": 5.2},
    {"id": "z03", "name": "HSR Layout",     "lat": 12.9116, "lon": 77.6473, "elevation": 892, "drainage_score": 0.40, "area_sqkm": 4.0},
    {"id": "z04", "name": "Marathahalli",   "lat": 12.9591, "lon": 77.6971, "elevation": 880, "drainage_score": 0.30, "area_sqkm": 3.8},
    {"id": "z05", "name": "Indiranagar",    "lat": 12.9784, "lon": 77.6408, "elevation": 910, "drainage_score": 0.55, "area_sqkm": 2.9},
    {"id": "z06", "name": "Whitefield",     "lat": 12.9698, "lon": 77.7499, "elevation": 870, "drainage_score": 0.28, "area_sqkm": 6.5},
    {"id": "z07", "name": "Electronic City","lat": 12.8452, "lon": 77.6602, "elevation": 860, "drainage_score": 0.32, "area_sqkm": 5.0},
    {"id": "z08", "name": "Banashankari",   "lat": 12.9255, "lon": 77.5468, "elevation": 920, "drainage_score": 0.50, "area_sqkm": 3.3},
    {"id": "z09", "name": "Hebbal",         "lat": 13.0353, "lon": 77.5950, "elevation": 905, "drainage_score": 0.38, "area_sqkm": 3.7},
    {"id": "z10", "name": "KR Puram",       "lat": 13.0050, "lon": 77.6960, "elevation": 875, "drainage_score": 0.22, "area_sqkm": 4.2},
    {"id": "z11", "name": "Rajajinagar",    "lat": 12.9922, "lon": 77.5530, "elevation": 915, "drainage_score": 0.48, "area_sqkm": 2.8},
    {"id": "z12", "name": "Yelahanka",      "lat": 13.1005, "lon": 77.5963, "elevation": 930, "drainage_score": 0.60, "area_sqkm": 4.5},
    {"id": "z13", "name": "Sarjapur Road",  "lat": 12.9010, "lon": 77.6870, "elevation": 885, "drainage_score": 0.27, "area_sqkm": 5.8},
    {"id": "z14", "name": "Jayanagar",      "lat": 12.9308, "lon": 77.5838, "elevation": 925, "drainage_score": 0.58, "area_sqkm": 2.5},
    {"id": "z15", "name": "Bommanahalli",   "lat": 12.8964, "lon": 77.6181, "elevation": 878, "drainage_score": 0.29, "area_sqkm": 4.1},
]

RISK_LEVELS = [
    (0.00, 0.25, "Low",     "#2ecc71"),
    (0.25, 0.50, "Medium",  "#f39c12"),
    (0.50, 0.75, "High",    "#e67e22"),
    (0.75, 1.01, "Extreme", "#e74c3c"),
]

def get_risk_info(probability):
    for lo, hi, level, color in RISK_LEVELS:
        if lo <= probability < hi:
            return {"level": level, "color": color}
    return {"level": "Extreme", "color": "#e74c3c"}
