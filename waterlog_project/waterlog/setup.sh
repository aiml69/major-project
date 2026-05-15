#!/usr/bin/env bash
# setup.sh — Install dependencies and train models
set -e
echo "🔧 Setting up Urban Water Logging Prediction System..."

pip install -r requirements.txt --break-system-packages -q
echo "✅ Dependencies installed."

echo "🧠 Training ML models (takes ~2-3 minutes)..."
python models/train_models.py

echo ""
echo "✅ Setup complete! Run the app with:"
echo "   python app.py"
echo "   Then open http://localhost:5000"
