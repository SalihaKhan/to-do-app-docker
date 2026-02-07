# PowerShell script to analyze cluster health - check node readiness and detect memory/CPU pressure

Write-Host "Analyzing cluster health..." -ForegroundColor Green

# Check if kubectl is available
if (!(Get-Command kubectl -ErrorAction SilentlyContinue)) {
    Write-Host "kubectl is not installed or not in PATH. Please install kubectl before proceeding." -ForegroundColor Red
    exit 1
}

Write-Host "Checking node status..." -ForegroundColor Yellow
kubectl get nodes

Write-Host ""
Write-Host "Checking node resource usage..." -ForegroundColor Yellow
kubectl top nodes

Write-Host ""
Write-Host "Checking for nodes with memory pressure..." -ForegroundColor Yellow
$memoryPressureNodes = kubectl get nodes -o json | ConvertFrom-Json | ForEach-Object { $_.items } | Where-Object { 
    $_.status.conditions | Where-Object { $_.type -eq "MemoryPressure" -and $_.status -eq "True" } 
} | ForEach-Object { $_.metadata.name }

if ($memoryPressureNodes) {
    $memoryPressureNodes
} else {
    Write-Host "No nodes with memory pressure found." -ForegroundColor Green
}

Write-Host ""
Write-Host "Checking for nodes with disk pressure..." -ForegroundColor Yellow
$diskPressureNodes = kubectl get nodes -o json | ConvertFrom-Json | ForEach-Object { $_.items } | Where-Object { 
    $_.status.conditions | Where-Object { $_.type -eq "DiskPressure" -and $_.status -eq "True" } 
} | ForEach-Object { $_.metadata.name }

if ($diskPressureNodes) {
    $diskPressureNodes
} else {
    Write-Host "No nodes with disk pressure found." -ForegroundColor Green
}

Write-Host ""
Write-Host "Checking for nodes with PID pressure..." -ForegroundColor Yellow
$pidPressureNodes = kubectl get nodes -o json | ConvertFrom-Json | ForEach-Object { $_.items } | Where-Object { 
    $_.status.conditions | Where-Object { $_.type -eq "PIDPressure" -and $_.status -eq "True" } 
} | ForEach-Object { $_.metadata.name }

if ($pidPressureNodes) {
    $pidPressureNodes
} else {
    Write-Host "No nodes with PID pressure found." -ForegroundColor Green
}

Write-Host ""
Write-Host "Checking for nodes not ready..." -ForegroundColor Yellow
$notReadyNodes = kubectl get nodes -o json | ConvertFrom-Json | ForEach-Object { $_.items } | Where-Object { 
    $_.status.conditions | Where-Object { $_.type -eq "Ready" -and $_.status -ne "True" } 
} | ForEach-Object { $_.metadata.name }

if ($notReadyNodes) {
    $notReadyNodes
} else {
    Write-Host "All nodes are ready." -ForegroundColor Green
}

Write-Host ""
Write-Host "Cluster health analysis completed." -ForegroundColor Green