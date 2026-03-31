#!/bin/bash
# Double-click this file on Mac to launch MD Converter

# Navigate to the script's directory (so it works when double-clicked)
cd "$(dirname "$0")"

echo "==============================="
echo "   MD Converter - Starting...  "
echo "==============================="
echo ""

# Check Python is installed
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed."
    echo "Please install it from https://www.python.org/downloads/"
    echo ""
    echo "Press any key to close..."
    read -n 1
    exit 1
fi

# Create virtual environment if it doesn't exist
if [ ! -d ".venv" ]; then
    echo "First-time setup: creating virtual environment..."
    python3 -m venv .venv
fi

# Activate virtual environment
source .venv/bin/activate

# Install/update dependencies quietly
echo "Checking dependencies..."
pip install -q -r requirements.txt 2>/dev/null

# Find an available port
PORT=8080
while lsof -i :$PORT &> /dev/null; do
    PORT=$((PORT + 1))
done

echo ""
echo "App running at: http://localhost:$PORT"
echo "Press Ctrl+C to stop."
echo ""

# Open browser after a short delay
(sleep 1.5 && open "http://localhost:$PORT") &

# Start the app
python3 app.py --port $PORT
