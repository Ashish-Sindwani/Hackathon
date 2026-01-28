@echo off
REM DEWA Store V2.0 - Python Flask Startup Script (Windows)

echo ========================================
echo DEWA Store V2.0 - Python Flask Version
echo ========================================
echo.

REM Check if Python is installed
python --version > nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH
    echo Please install Python from: https://www.python.org/downloads/
    pause
    exit /b 1
)

REM Check if virtual environment exists
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Install dependencies
echo Installing dependencies...
pip install -r requirements.txt

REM Create .env file if it doesn't exist
if not exist ".env" (
    echo Creating .env file...
    (
        echo FLASK_ENV=development
        echo FLASK_APP=run.py
        echo SECRET_KEY=dev-secret-key-change-in-production
        echo JWT_SECRET_KEY=jwt-secret-key-change-in-production
        echo SQLALCHEMY_DATABASE_URI=sqlite:///dewastore.db
        echo SERVER_PORT=8080
    ) > .env
    echo .env file created with defaults
)

echo.
echo ========================================
echo Starting DEWA Store V2.0 - Python Flask
echo ========================================
echo.

REM Start the Flask application
python run.py

pause
