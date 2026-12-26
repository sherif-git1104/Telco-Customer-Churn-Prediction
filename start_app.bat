@echo off
setlocal
cd /d "%~dp0"

where python >nul 2>nul
if errorlevel 1 (
    echo Python was not found. Install Python 3.11 and add it to PATH.
    pause
    exit /b 1
)

python -m pip install -r requirements.txt
if errorlevel 1 (
    echo Failed to install application dependencies.
    pause
    exit /b 1
)

start "" "http://localhost:8501"
python -m streamlit run app.py --server.address localhost --server.port 8501 --server.headless false

pause
