@echo off
REM FashionHub E-Commerce Store Launcher
REM This script sets up and runs the Django development server

echo.
echo ========================================
echo   FashionHub E-Commerce Store
echo   Offline Demo Launcher
echo ========================================
echo.

REM Change to project directory
cd /d "c:\Users\USER\Desktop\pfa project\clothing_store"

REM Activate virtual environment
echo Activating virtual environment...
call ..\\.venv\\Scripts\\activate.bat

REM Apply migrations (just in case)
echo Checking database...
python manage.py migrate --no-input >nul 2>&1

REM Run server
echo.
echo ========================================
echo Starting FashionHub Server...
echo ========================================
echo.
echo Website: http://127.0.0.1:8000/
echo Admin:   http://127.0.0.1:8000/admin/
echo.
echo Admin Login:
echo   Username: admin
echo   Password: admin123
echo.
echo Press Ctrl+C to stop the server
echo ========================================
echo.

python manage.py runserver

pause
