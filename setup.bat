#!/bin/bash

# Windows batch equivalent for setup using npm

@echo off
REM GitHub Ticket Automation System - Setup Script (Windows)
REM This script sets up the entire project for development

echo 🚀 GitHub Ticket Automation System - Setup
echo ===========================================
echo.

REM Check Python
echo Checking Python installation...
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python not found. Please install Python 3.8+
    exit /b 1
)
for /f "tokens=2" %%i in ('python --version 2^>^&1') do set PYTHON_VERSION=%%i
echo ✓ Python %PYTHON_VERSION%
echo.

REM Check Node.js
echo Checking Node.js installation...
node --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Node.js not found. Please install Node.js 16+
    exit /b 1
)
for /f %%i in ('node --version') do set NODE_VERSION=%%i
echo ✓ Node %NODE_VERSION%
echo.

REM Setup Backend
echo Setting up Backend...
cd backend

echo Creating virtual environment...
python -m venv venv

echo Activating virtual environment...
call venv\Scripts\activate

echo Installing Python dependencies...
python -m pip install --upgrade pip
pip install -r requirements.txt

echo Copying environment template...
if not exist ".env" (
    copy .env.example .env
    echo ⚠️  Created .env file. Please edit with your GitHub credentials
)

echo ✓ Backend setup complete
echo.

REM Setup Frontend
cd ..\frontend
echo Setting up Frontend...

echo Installing Node dependencies...
call npm install

echo Copying environment template...
if not exist ".env" (
    copy .env.example .env
)

echo ✓ Frontend setup complete
echo.

REM Summary
echo ===========================================
echo ✓ Setup complete!
echo ===========================================
echo.
echo 📝 Next steps:
echo.
echo 1. Configure GitHub credentials:
echo    - Edit: backend\.env
echo    - Set GITHUB_TOKEN, PROJECT_ID, etc.
echo.
echo 2. Start Backend (from backend\ directory):
echo    venv\Scripts\activate
echo    python -m app.main
echo.
echo 3. Start Frontend (from frontend\ directory):
echo    npm run dev
echo.
echo 4. Open browser: http://localhost:3000
echo.
echo 📚 Documentation:
echo    - Main: README.md
echo    - Backend: backend\README.md
echo    - Frontend: frontend\README.md
echo.
pause
