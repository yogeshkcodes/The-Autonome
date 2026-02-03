$currentDir = Get-Location
Write-Host "Initializing The Autonome Protocol..." -ForegroundColor Green

# Start Backend
Write-Host "Starting Nerve Center (Backend)..." -ForegroundColor Cyan
Start-Process powershell -ArgumentList "-NoExit", "cd 'd:\SOIP\TheAutonome\agent'; python -m uvicorn server:app --host 0.0.0.0 --port 8000 --reload"

# Start Frontend
Write-Host "Launching Cyberpunk Interface (Frontend)..." -ForegroundColor Magenta
Start-Process powershell -ArgumentList "cd 'd:\SOIP\TheAutonome\dashboard'; npm run dev"

Write-Host "SYSTEMS ONLINE." -ForegroundColor Green
Write-Host "Access the Dashboard at: http://localhost:5173"
