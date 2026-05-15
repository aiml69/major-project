#!/bin/bash
echo "=== Bengaluru Water Logging Prediction System ==="
cd "$(dirname "$0")"
pip install -r requirements.txt -q
python app.py
