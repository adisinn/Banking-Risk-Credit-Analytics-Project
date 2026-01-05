#!/bin/bash
echo "========================================"
echo "Banking Risk Analysis Dashboard"
echo "========================================"
echo ""

echo "[1/3] Checking Python installation..."
python3 --version || python --version
if [ $? -ne 0 ]; then
    echo "ERROR: Python is not installed or not in PATH!"
    echo "Please install Python 3.8+ from https://www.python.org/"
    exit 1
fi
echo "Python found!"
echo ""

echo "[2/3] Installing/updating dependencies..."
python3 -m pip install --upgrade pip || python -m pip install --upgrade pip
python3 -m pip install -r requirements.txt || python -m pip install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to install dependencies!"
    exit 1
fi
echo "Dependencies installed successfully!"
echo ""

echo "[3/3] Starting Streamlit app..."
echo ""
echo "Dashboard will open in your browser at http://localhost:8501"
echo "Press Ctrl+C to stop the server"
echo ""
python3 -m streamlit run streamlit_dashboard.py || python -m streamlit run streamlit_dashboard.py
