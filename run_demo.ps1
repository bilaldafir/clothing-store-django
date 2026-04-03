# FashionHub E-Commerce Store Launcher (PowerShell)
# This script sets up and runs the Django development server

Write-Host ""
Write-Host "========================================"
Write-Host "  FashionHub E-Commerce Store" -ForegroundColor Cyan
Write-Host "  Offline Demo Launcher" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Change to project directory
Set-Location "c:\Users\USER\Desktop\pfa project\clothing_store"

# Activate virtual environment
Write-Host "Activating virtual environment..." -ForegroundColor Yellow
& "..\\.venv\\Scripts\\Activate.ps1"

# Apply migrations
Write-Host "Checking database..." -ForegroundColor Yellow
python manage.py migrate --no-input | Out-Null

# Display startup info
Write-Host ""
Write-Host "========================================" -ForegroundColor Green
Write-Host "Starting FashionHub Server..." -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Green
Write-Host ""
Write-Host "Website: http://127.0.0.1:8000/" -ForegroundColor Cyan
Write-Host "Admin:   http://127.0.0.1:8000/admin/" -ForegroundColor Cyan
Write-Host ""
Write-Host "Admin Login:" -ForegroundColor Yellow
Write-Host "  Username: admin" -ForegroundColor White
Write-Host "  Password: admin123" -ForegroundColor White
Write-Host ""
Write-Host "Press Ctrl+C to stop the server" -ForegroundColor Yellow
Write-Host "========================================" -ForegroundColor Green
Write-Host ""

# Run server
python manage.py runserver

Read-Host "Press Enter to exit"
