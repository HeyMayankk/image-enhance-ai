@echo off
title AI Room Enhancement Tool
echo ========================================
echo   AI Room Enhancement Tool
echo ========================================
echo.

REM Check if virtual environment exists
if not exist venv (
    echo [ERROR] Virtual environment not found!
    echo Please run setup.bat first
    echo.
    pause
    exit /b 1
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Start the application
echo.
echo ========================================
echo   Starting Application...
echo ========================================
echo.
echo The application will start in a few seconds...
echo When ready, open your browser to:
echo   http://localhost:5000
echo.
echo Press Ctrl+C to stop the server
echo ========================================
echo.

python app.py

pause
