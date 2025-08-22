@echo off
REM SkyMail AI Development Script for Windows
REM This script starts both frontend and backend services for local development

echo 🚀 SkyMail AI Development Environment
echo =====================================

REM Check if Node.js is installed
where node >nul 2>nul
if %errorlevel% neq 0 (
    echo [ERROR] Node.js is not installed. Please install Node.js 18+
    pause
    exit /b 1
)

REM Check if npm is installed
where npm >nul 2>nul
if %errorlevel% neq 0 (
    echo [ERROR] npm is not installed. Please install npm
    pause
    exit /b 1
)

REM Check if Python is installed
where python >nul 2>nul
if %errorlevel% neq 0 (
    echo [ERROR] Python is not installed. Please install Python 3.9+
    pause
    exit /b 1
)

echo [INFO] All dependencies are installed

REM Check and create environment files
if not exist "frontend\.env.local" (
    echo [WARNING] frontend\.env.local not found. Creating from example...
    copy "frontend\env.example" "frontend\.env.local"
    echo [SUCCESS] Created frontend\.env.local
)

if not exist "backend\.env" (
    echo [WARNING] backend\.env not found. Creating from example...
    copy "backend\env.example" "backend\.env"
    echo [SUCCESS] Created backend\.env
)

REM Install frontend dependencies if needed
if not exist "frontend\node_modules" (
    echo [INFO] Installing frontend dependencies...
    cd frontend
    npm install
    cd ..
    echo [SUCCESS] Frontend dependencies installed
) else (
    echo [INFO] Frontend dependencies already installed
)

REM Install backend dependencies
echo [INFO] Installing backend dependencies...
cd backend

REM Create virtual environment if it doesn't exist
if not exist "venv" (
    echo [INFO] Creating Python virtual environment...
    python -m venv venv
)

REM Activate virtual environment and install dependencies
call venv\Scripts\activate.bat
pip install -r requirements.txt
cd ..

echo [SUCCESS] Backend dependencies installed

REM Start services
echo [INFO] Starting SkyMail AI services...

REM Start backend in a new window
start "SkyMail AI Backend" cmd /k "cd backend && call venv\Scripts\activate.bat && uvicorn main:app --reload --host 0.0.0.0 --port 8000"

REM Wait a moment for backend to start
timeout /t 3 /nobreak >nul

REM Start frontend in a new window
start "SkyMail AI Frontend" cmd /k "cd frontend && npm run dev"

echo [SUCCESS] Services started successfully!
echo [INFO] Frontend: http://localhost:3000
echo [INFO] Backend: http://localhost:8000
echo [INFO] API Docs: http://localhost:8000/docs
echo [INFO] Close the command windows to stop the services

pause
