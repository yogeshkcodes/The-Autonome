$host.UI.RawUI.WindowTitle = "The Autonome - Launcher"
Write-Host "Initializing The Autonome..." -ForegroundColor Cyan

# 1. Start Backend in a new window
Write-Host "Starting Brain (Backend)..." -ForegroundColor Green
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd 'd:\SOIP\TheAutonome'; python -m uvicorn agent.server:app --host 0.0.0.0 --port 8000"

# 2. Wait a moment
Start-Sleep -Seconds 3

# 3. Start Frontend in a new window
Write-Host "Starting Dashboard (Frontend)..." -ForegroundColor Green
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd 'd:\SOIP\TheAutonome\dashboard'; npm run dev"

Write-Host "Done! Access the dashboard at http://localhost:5173" -ForegroundColor Yellow
