@echo off
title VisualPulse AI - Quick Launcher
color 0A
cls
echo ==================================================
echo   VISUALPULSE AI - STANDALONE LAUNCHER
echo ==================================================
echo.
echo [1/2] Navigating to project directory...
cd /d "%~dp0"

echo [2/2] Launching VisualPulse AI Control Center...
start pythonw VisualPulse_ControlCenter.pyw

echo.
echo Done! Control Center is running in the background.
echo You can access the Web App at: http://127.0.0.1:5000
echo.
timeout /t 3 >nul
