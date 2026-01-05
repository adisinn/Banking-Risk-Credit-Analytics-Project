@echo off
echo ========================================
echo Installing Dashboard Dependencies
echo ========================================
echo.

echo Checking Python installation...
python --version
if errorlevel 1 (
    echo.
    echo ERROR: Python is not installed or not in PATH!
    echo.
    echo Please:
    echo 1. Install Python 3.8+ from https://www.python.org/
    echo 2. Make sure to check "Add Python to PATH" during installation
    echo 3. Restart your terminal/command prompt after installation
    echo.
    pause
    exit /b 1
)

echo.
echo Python found! Upgrading pip...
python -m pip install --upgrade pip

echo.
echo Installing required packages...
python -m pip install streamlit>=1.28.0
python -m pip install plotly>=5.17.0
python -m pip install pandas>=1.5.0
python -m pip install numpy>=1.23.0
python -m pip install matplotlib>=3.6.0
python -m pip install seaborn>=0.12.0

echo.
echo ========================================
echo Installation Complete!
echo ========================================
echo.
echo You can now run the dashboard using:
echo   run_dashboard.bat
echo.
echo Or manually with:
echo   python -m streamlit run streamlit_dashboard.py
echo.
pause
