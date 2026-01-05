@echo off
echo ========================================
echo Banking Risk Analysis Dashboard
echo ========================================
echo.

echo [1/3] Checking Python installation...
python --version
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH!
    echo Please install Python 3.8+ from https://www.python.org/
    pause
    exit /b 1
)
echo Python found!
echo.

echo [2/3] Installing/updating dependencies...
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install dependencies!
    pause
    exit /b 1
)
echo Dependencies installed successfully!
echo.

echo [3/3] Starting Streamlit app...
echo.
echo Dashboard will open in your browser at http://localhost:8501
echo Press Ctrl+C to stop the server
echo.
python -m streamlit run streamlit_dashboard.py
pause
