@echo off
REM Pastry Delivery - Start All Services Script (Windows)
REM This script starts all microservices in separate command prompt windows

echo.
echo 🥐 Starting Pastry Delivery Services...
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed. Please install Python 3.8+
    pause
    exit /b 1
)

REM Check if required packages are installed
python -m pip show flask >nul 2>&1
if errorlevel 1 (
    echo ⚠️  Dependencies not installed. Running: pip install -r backend/requirements.txt
    pip install -r backend/requirements.txt
)

echo Starting services...
echo.

REM Get the current directory
set SCRIPT_DIR=%cd%

REM Start API Gateway (Port 5000)
echo 📍 Starting API Gateway (Port 5000)...
start "API Gateway - Port 5000" cmd /k "cd /d %SCRIPT_DIR%\backend\api_gateway && python app.py"
timeout /t 2 /nobreak

REM Start Customer Service (Port 5001)
echo 📍 Starting Customer Service (Port 5001)...
start "Customer Service - Port 5001" cmd /k "cd /d %SCRIPT_DIR%\backend\services\customer_service && python app.py"
timeout /t 2 /nobreak

REM Start Restaurant Service (Port 5002)
echo 📍 Starting Restaurant Service (Port 5002)...
start "Restaurant Service - Port 5002" cmd /k "cd /d %SCRIPT_DIR%\backend\services\restaurant_service && python app.py"
timeout /t 2 /nobreak

REM Start Menu Service (Port 5003)
echo 📍 Starting Menu Service (Port 5003)...
start "Menu Service - Port 5003" cmd /k "cd /d %SCRIPT_DIR%\backend\services\menu_service && python app.py"
timeout /t 2 /nobreak

REM Start Order Service (Port 5004)
echo 📍 Starting Order Service (Port 5004)...
start "Order Service - Port 5004" cmd /k "cd /d %SCRIPT_DIR%\backend\services\order_service && python app.py"
timeout /t 2 /nobreak

echo.
echo ✅ All services have been started!
echo.
echo Service URLs:
echo   • API Gateway: http://localhost:5000
echo   • Customer Service: http://localhost:5001
echo   • Restaurant Service: http://localhost:5002
echo   • Menu Service: http://localhost:5003
echo   • Order Service: http://localhost:5004
echo.
echo Frontend:
echo   cd frontend
echo   python -m http.server 8000
echo   Visit http://localhost:8000
echo.
echo Stop services: Close the command prompt windows
echo.
pause
