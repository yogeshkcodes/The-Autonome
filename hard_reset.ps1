
Write-Host "--- THE AUTONOME: HARD RESET SEQUENCE ---" -ForegroundColor Cyan

# 1. Kill Node (Frontend)
Write-Host "Terminating Frontend..."
Stop-Process -Name "node" -Force -ErrorAction SilentlyContinue

# 2. Find and Kill process on Port 8000 (Backend)
$port = 8000
$tcp = Get-NetTCPConnection -LocalPort $port -ErrorAction SilentlyContinue

if ($tcp) {
    $pid_to_kill = $tcp.OwningProcess
    Write-Host "Found process $pid_to_kill on port $port. Terminating..."
    Stop-Process -Id $pid_to_kill -Force -ErrorAction SilentlyContinue
    Write-Host "Backend Killed."
}
else {
    Write-Host "Port $port is clear."
}

# 3. Cleanup Python (Just to be safe)
Stop-Process -Name "python" -Force -ErrorAction SilentlyContinue

Write-Host "--- SYSTEM CLEAN. RESTARTING... ---" -ForegroundColor Green

# 4. Start Backend
Start-Process -FilePath "python" -ArgumentList "-m uvicorn agent.server:app --host 0.0.0.0 --port 8000" -WorkingDirectory "d:\SOIP\TheAutonome" -WindowStyle Minimized
Write-Host "Backend Launched."

# 5. Start Frontend
Start-Process -FilePath "npm" -ArgumentList "run dev" -WorkingDirectory "d:\SOIP\TheAutonome\dashboard" -WindowStyle Minimized
Write-Host "Frontend Launched."

Write-Host "Waiting 10s for boot..."
Start-Sleep -Seconds 10
Write-Host "--- ONLINE ---"
