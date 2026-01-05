@echo off
echo ========================================
echo Banking Risk Analysis Dashboard
echo ========================================
echo.

echo Starting dashboard...
echo.
echo IMPORTANT: If you see a blank page:
echo 1. Check the terminal for error messages
echo 2. Press F12 in browser to check console
echo 3. Try clearing browser cache (Ctrl+Shift+Delete)
echo 4. Try a different browser
echo.
echo Dashboard will open at: http://localhost:8501
echo Press Ctrl+C to stop
echo.

python -m streamlit run streamlit_dashboard.py --server.headless=false

pause
