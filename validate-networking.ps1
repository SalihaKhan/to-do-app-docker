# PowerShell script to validate networking - check frontend → backend and backend → database connectivity

Write-Host "Validating networking connectivity in the todo-app namespace..." -ForegroundColor Green

# Check if kubectl is available
if (!(Get-Command kubectl -ErrorAction SilentlyContinue)) {
    Write-Host "kubectl is not installed or not in PATH. Please install kubectl before proceeding." -ForegroundColor Red
    exit 1
}

# Check services
Write-Host "Checking services in todo-app namespace..." -ForegroundColor Yellow
kubectl get svc -n todo-app

# Check endpoints for each service
Write-Host ""
Write-Host "Checking endpoints for each service..." -ForegroundColor Yellow
kubectl get endpoints -n todo-app

# Validate that services have active endpoints
$services = kubectl get svc -n todo-app -o json | ConvertFrom-Json | ForEach-Object { $_.items }

foreach ($service in $services) {
    Write-Host "Service: $($service.metadata.name)" -ForegroundColor Cyan
    $endpoints = kubectl get endpoints $service.metadata.name -n todo-app -o json | ConvertFrom-Json
    
    if ($endpoints.subsets -and $endpoints.subsets.addresses.Count -gt 0) {
        Write-Host "  ✓ Has active endpoints: $($endpoints.subsets.addresses.Count) pod(s)" -ForegroundColor Green
        foreach ($addr in $endpoints.subsets.addresses) {
            Write-Host "    - Pod IP: $($addr.ip)" -ForegroundColor Gray
        }
    } else {
        Write-Host "  ✗ No active endpoints" -ForegroundColor Red
    }
    
    # Check service ports
    foreach ($port in $service.spec.ports) {
        Write-Host "  Port: $($port.port)/$($port.protocol) -> TargetPort: $($port.targetPort)" -ForegroundColor Gray
    }
    Write-Host ""
}

# Check network policies if they exist
Write-Host "Checking for network policies..." -ForegroundColor Yellow
$netPolicies = kubectl get networkpolicy -n todo-app -o json 2>$null
if ($LASTEXITCODE -eq 0) {
    $netPoliciesObj = $netPolicies | ConvertFrom-Json
    if ($netPoliciesObj.items.Count -gt 0) {
        Write-Host "Found network policies that may affect connectivity:" -ForegroundColor Yellow
        foreach ($policy in $netPoliciesObj.items) {
            Write-Host "  - $($policy.metadata.name)" -ForegroundColor Gray
        }
    } else {
        Write-Host "No network policies found." -ForegroundColor Green
    }
} else {
    Write-Host "No network policies found." -ForegroundColor Green
}

# Test connectivity using kubectl exec (if pods are running)
Write-Host ""
Write-Host "Testing internal connectivity between services..." -ForegroundColor Yellow

# Get backend service details
$backendSvc = $services | Where-Object { $_.metadata.name -like "*backend*" }
if ($backendSvc) {
    $backendName = $backendSvc.metadata.name
    $backendPort = $backendSvc.spec.ports[0].port
    
    Write-Host "Backend service '$backendName' is available on port $backendPort" -ForegroundColor Gray
    
    # Try to find a frontend pod to test from
    $frontendPods = kubectl get pods -n todo-app -l app=frontend -o json | ConvertFrom-Json | ForEach-Object { $_.items }
    
    if ($frontendPods.Count -gt 0) {
        $frontendPod = $frontendPods[0].metadata.name
        Write-Host "Testing connectivity from frontend pod '$frontendPod' to backend service..." -ForegroundColor Gray
        
        # Try to curl the backend from the frontend pod
        $result = kubectl exec $frontendPod -n todo-app -- curl -s -o /dev/null -w "%{http_code}" http://$backendName:$backendPort/ 2>$null
        if ($LASTEXITCODE -eq 0) {
            if ($result -eq 200) {
                Write-Host "  ✓ Frontend → Backend connectivity: SUCCESS (HTTP $result)" -ForegroundColor Green
            } else {
                Write-Host "  ⚠ Frontend → Backend connectivity: PARTIAL (HTTP $result)" -ForegroundColor Yellow
            }
        } else {
            Write-Host "  ✗ Frontend → Backend connectivity: FAILED" -ForegroundColor Red
        }
    } else {
        Write-Host "No frontend pods found to test connectivity from." -ForegroundColor Yellow
    }
}

# Check backend → database connectivity
$dbPods = kubectl get pods -n todo-app -l app=postgresql -o json | ConvertFrom-Json | ForEach-Object { $_.items }
$backendPods = kubectl get pods -n todo-app -l app=backend -o json | ConvertFrom-Json | ForEach-Object { $_.items }

if ($dbPods.Count -gt 0 -and $backendPods.Count -gt 0) {
    $dbPod = $dbPods[0].metadata.name
    $backendPod = $backendPods[0].metadata.name
    
    Write-Host "Testing connectivity from backend pod '$backendPod' to database pod '$dbPod'..." -ForegroundColor Gray
    
    # Check if the backend can reach the database using telnet or similar
    # Since we can't guarantee telnet is available, we'll check the backend logs for DB connection status
    $dbConnectivityLog = kubectl logs $backendPod -n todo-app 2>&1 | Select-String -Pattern "connected|connection|database|db|error|failed" | Select-Object -Last 5
    
    if ($dbConnectivityLog) {
        Write-Host "Recent database connectivity logs from backend:" -ForegroundColor Gray
        $dbConnectivityLog | ForEach-Object { Write-Host "  $_" -ForegroundColor Gray }
    }
    
    # Look for specific database connection success/failure indicators
    $dbSuccess = kubectl logs $backendPod -n todo-app 2>&1 | Select-String -Pattern "connected|connection.*success|db.*ready"
    $dbFailure = kubectl logs $backendPod -n todo-app 2>&1 | Select-String -Pattern "connection.*failed|db.*error|connection refused|timeout"
    
    if ($dbFailure) {
        Write-Host "  ✗ Backend → Database connectivity: FAILED (found error indicators)" -ForegroundColor Red
    } elseif ($dbSuccess) {
        Write-Host "  ✓ Backend → Database connectivity: SUCCESS (found success indicators)" -ForegroundColor Green
    } else {
        Write-Host "  ? Backend → Database connectivity: UNKNOWN (no clear indicators found)" -ForegroundColor Yellow
    }
} else {
    Write-Host "Could not test Backend → Database connectivity (missing pods)" -ForegroundColor Yellow
}

Write-Host ""
Write-Host "Networking validation completed." -ForegroundColor Green