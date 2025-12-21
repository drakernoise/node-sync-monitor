@echo off
REM Quick start script for Windows

echo ========================================
echo  Blockchain Node Sync Monitor
echo  Quick Start
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorLevel% neq 0 (
    echo [ERROR] Python is not installed or not in PATH
    echo Please install Python 3.7 or higher from python.org
    pause
    exit /b 1
)

echo [OK] Python found
echo.

REM Install dependencies
echo [INFO] Installing dependencies...
pip install -r requirements.txt

if %errorLevel% neq 0 (
    echo [ERROR] Failed to install dependencies
    pause
    exit /b 1
)

echo.
echo ========================================
echo  Setup Complete!
echo ========================================
echo.
echo Usage examples:
echo.
echo   # Single check (Hive Engine)
echo   python node_monitor.py
echo.
echo   # Continuous monitoring
echo   python node_monitor.py --continuous
echo.
echo   # Spanish interface
echo   python node_monitor.py --lang es --continuous
echo.
echo   # Monitor Blurt node
echo   python node_monitor.py --chain blurt --continuous
echo.
pause
