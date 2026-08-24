@echo off
REM Kashinath Institute AI Chatbot - Verification Script for Windows

echo.
echo ============================================
echo Kashinath Institute AI Chatbot
echo System Verification
echo ============================================
echo.

python verify_setup.py

if %errorlevel% equ 0 (
    echo.
    echo Ready to start? Press Enter to launch the chatbot...
    pause
    start http://localhost:5000
    python app.py
) else (
    echo.
    echo Please fix the issues above before continuing.
    pause
)
