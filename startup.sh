#!/bin/bash

# DEWA Store V2.0 - Python Flask Startup Script (Linux/macOS)

echo "========================================"
echo "DEWA Store V2.0 - Python Flask Version"
echo "========================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed"
    echo "Please install Python from: https://www.python.org/downloads/"
    exit 1
fi

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
source venv/bin/activate

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements.txt

# Create .env file if it doesn't exist
if [ ! -f ".env" ]; then
    echo "Creating .env file..."
    cat > .env << EOF
FLASK_ENV=development
FLASK_APP=run.py
SECRET_KEY=dev-secret-key-change-in-production
JWT_SECRET_KEY=jwt-secret-key-change-in-production
SQLALCHEMY_DATABASE_URI=sqlite:///dewastore.db
SERVER_PORT=8080
EOF
    echo ".env file created with defaults"
fi

echo ""
echo "========================================"
echo "Starting DEWA Store V2.0 - Python Flask"
echo "========================================"
echo ""

# Start the Flask application
python run.py
