@echo off
REM Kashinath Institute AI Chatbot - Quick Start Script for Windows

echo.
echo ============================================
echo Kashinath Institute AI Chatbot
echo ============================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://www.python.org/
    pause
    exit /b 1
)

echo ✓ Python found
echo.

REM Check if requirements.txt exists
if not exist requirements.txt (
    echo ERROR: requirements.txt not found in current directory
    pause
    exit /b 1
)

echo Installing dependencies...
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo ERROR: Failed to install dependencies
    echo Try running: pip install --upgrade pip
    pause
    exit /b 1
)

echo.
echo ✓ Dependencies installed successfully
echo.

echo Starting Kashinath AI Chatbot...
echo.
echo The server is running at: http://localhost:5000
echo.
echo Press Ctrl+C to stop the server
echo.
python app.py

pause
