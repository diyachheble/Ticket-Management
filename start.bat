#!/bin/bash

# Windows batch equivalent
@echo off
echo 🚀 Starting GitHub Ticket Automation System...
echo.

REM Check if running from project root
if not exist setup.bat (
    echo ❌ Please run this script from the project root directory
    exit /b 1
)

if "%1"=="backend" (
    echo Starting Backend...
    cd backend
    call venv\Scripts\activate
    python -m app.main
) else if "%1"=="frontend" (
    echo Starting Frontend...
    cd frontend
    call npm run dev
) else (
    echo Starting both services...
    echo Please run backend and frontend in separate terminals:
    echo.
    echo Terminal 1 - Backend:
    echo   cd backend
    echo   venv\Scripts\activate
    echo   python -m app.main
    echo.
    echo Terminal 2 - Frontend:
    echo   cd frontend
    echo   npm run dev
)

if "%1"=="" (
    echo Usage: start.bat [backend^|frontend]
)

pause
