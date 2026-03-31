@echo off
title MD Converter
cd /d "%~dp0"

echo ===============================
echo    MD Converter - Starting...
echo ===============================
echo.

where python >nul 2>nul
if %errorlevel% neq 0 (
    echo ERROR: Python is not installed.
    echo Please install it from https://www.python.org/downloads/
    echo.
    pause
    exit /b 1
)

if not exist ".venv" (
    echo First-time setup: creating virtual environment...
    python -m venv .venv
)

call .venv\Scripts\activate.bat

echo Checking dependencies...
pip install -q -r requirements.txt 2>nul

echo.
echo App running at: http://localhost:8080
echo Press Ctrl+C to stop.
echo.

start "" http://localhost:8080
python app.py --port 8080
