# PowerShell script to analyze pod failures - inspect logs and identify environment or database errors

Write-Host "Analyzing pod failures in the todo-app namespace..." -ForegroundColor Green

# Check if kubectl is available
if (!(Get-Command kubectl -ErrorAction SilentlyContinue)) {
    Write-Host "kubectl is not installed or not in PATH. Please install kubectl before proceeding." -ForegroundColor Red
    exit 1
}

# Get all pods in the todo-app namespace
Write-Host "Getting pods in todo-app namespace..." -ForegroundColor Yellow
kubectl get pods -n todo-app

Write-Host ""
Write-Host "Checking for pods in crashloopbackoff or other error states..." -ForegroundColor Yellow

# Find pods that are not running properly
$problemPods = kubectl get pods -n todo-app -o json | ConvertFrom-Json | ForEach-Object { $_.items } | Where-Object { 
    $_.status.phase -notin @("Running", "Succeeded")
}

if ($problemPods) {
    foreach ($pod in $problemPods) {
        Write-Host "Found problematic pod: $($pod.metadata.name) in phase: $($pod.status.phase)" -ForegroundColor Red
        
        # Get detailed info about the pod
        Write-Host "Detailed pod status:" -ForegroundColor Yellow
        kubectl describe pod $pod.metadata.name -n todo-app
        
        Write-Host "Logs from pod $($pod.metadata.name):" -ForegroundColor Yellow
        kubectl logs $pod.metadata.name -n todo-app --previous
        
        Write-Host ""
    }
} else {
    Write-Host "No pods in error states found." -ForegroundColor Green
}

# Check for pods with restarts
Write-Host "Checking for pods with restarts..." -ForegroundColor Yellow
$restartedPods = kubectl get pods -n todo-app -o json | ConvertFrom-Json | ForEach-Object { $_.items } | Where-Object { 
    $_.status.containerStatuses | Where-Object { $_.restartCount -gt 0 }
}

if ($restartedPods) {
    foreach ($pod in $restartedPods) {
        $restartCount = ($pod.status.containerStatuses | Measure-Object -Property restartCount -Maximum).Maximum
        Write-Host "Pod $($pod.metadata.name) has restarted $restartCount times" -ForegroundColor Red
        
        # Get logs for pods with restarts
        Write-Host "Recent logs from pod $($pod.metadata.name):" -ForegroundColor Yellow
        kubectl logs $pod.metadata.name -n todo-app
        
        Write-Host ""
    }
} else {
    Write-Host "No pods with restarts found." -ForegroundColor Green
}

# Look for specific error patterns in backend logs
Write-Host "Checking backend logs for database connection errors..." -ForegroundColor Yellow
$backendPods = kubectl get pods -n todo-app -l app=backend -o json | ConvertFrom-Json | ForEach-Object { $_.items }
foreach ($pod in $backendPods) {
    $dbErrors = kubectl logs $pod.metadata.name -n todo-app 2>&1 | Select-String -Pattern "database|connection|error|ConnectionError|OperationalError|SQL|DB"
    if ($dbErrors) {
        Write-Host "Potential database errors found in pod $($pod.metadata.name):" -ForegroundColor Red
        $dbErrors
    }
}

# Look for environment variable errors
Write-Host "Checking logs for environment variable errors..." -ForegroundColor Yellow
foreach ($pod in $backendPods) {
    $envErrors = kubectl logs $pod.metadata.name -n todo-app 2>&1 | Select-String -Pattern "env|environment|ENV|missing|undefined|NoneType|KeyError"
    if ($envErrors) {
        Write-Host "Potential environment variable errors found in pod $($pod.metadata.name):" -ForegroundColor Red
        $envErrors
    }
}

Write-Host ""
Write-Host "Pod failure analysis completed." -ForegroundColor Green