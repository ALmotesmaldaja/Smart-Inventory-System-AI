@echo off
title Smart Inventory System AI (Launcher)
set LOGFILE=launcher_log.txt

echo =======================================
echo   SMART INVENTORY SYSTEM - AI LAUNCHER
echo =======================================
echo Log file: %LOGFILE%
echo.

:: Kill any old processes
echo Killing previous Streamlit/Electron sessions...
taskkill /IM electron.exe /F >nul 2>&1
taskkill /IM python.exe /F >nul 2>&1
taskkill /IM chrome.exe /F >nul 2>&1

echo Starting clean environment...
echo --------------------------------------- >> %LOGFILE%
echo START: %DATE% %TIME% >> %LOGFILE%

:: Check Python
python --version >nul 2>>%LOGFILE%
IF %ERRORLEVEL% NEQ 0 (
    echo ERROR: Python not installed! >> %LOGFILE%
    echo Install Python first.
    pause
    exit
)

:: Check Node.js
node --version >nul 2>>%LOGFILE%
IF %ERRORLEVEL% NEQ 0 (
    echo ERROR: Node.js not installed! >> %LOGFILE%
    echo Install Node.js first.
    pause
    exit
)

:: Check Virtual Environment
if not exist "%cd%\venv310\Scripts\activate.bat" (
    echo ERROR: venv310 missing! >> %LOGFILE%
    echo Create it using:
    echo python -m venv venv310
    pause
    exit
)

echo Environment OK.

:: Start Streamlit WITHOUT opening browser
echo Starting backend (Streamlit)...
start "Backend" cmd /k "cd gui_app && ..\venv310\Scripts\activate && streamlit run Login.py --server.headless true --browser.gatherUsageStats false"

echo Waiting for backend to initialize...
timeout /t 6 >nul

:: Detect Streamlit port
echo Detecting Streamlit port...
for /f "tokens=2 delims=:" %%A in ('netstat -ano ^| findstr "LISTEN" ^| findstr "850"') do set PORT=%%A

if "%PORT%"=="" (
    set PORT=8501
)

echo Backend running on port %PORT% >> %LOGFILE%
echo Starting Electron on port %PORT%...

:: Write port to config for Electron
echo {"port": %PORT%} > electron_app\config.json

:: Start Electron
cd electron_app
npm start

exit
