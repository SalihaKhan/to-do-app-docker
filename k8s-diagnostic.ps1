# PowerShell script to diagnose common Kubernetes deployment issues

Write-Host "Kubernetes Deployment Diagnostic Tool" -ForegroundColor Green
Write-Host "=====================================" -ForegroundColor Green

# Check cluster connectivity
Write-Host "`n1. Checking cluster connectivity..." -ForegroundColor Cyan
try {
    $clusterInfo = kubectl cluster-info 2>$null
    if ($LASTEXITCODE -eq 0) {
        Write-Host "✓ Cluster is accessible" -ForegroundColor Green
    } else {
        Write-Host "✗ Cluster is not accessible" -ForegroundColor Red
    }
} catch {
    Write-Host "✗ Error checking cluster info" -ForegroundColor Red
}

# Check nodes status
Write-Host "`n2. Checking node status..." -ForegroundColor Cyan
try {
    $nodes = kubectl get nodes 2>$null
    Write-Host $nodes
} catch {
    Write-Host "✗ Error getting node status" -ForegroundColor Red
}

# Check for CrashLoopBackOff pods
Write-Host "`n3. Checking for CrashLoopBackOff pods..." -ForegroundColor Cyan
try {
    $crashLoopPods = kubectl get pods --all-namespaces -o json | ConvertFrom-Json | Select-Object -ExpandProperty items | Where-Object { 
        $_.status.containerStatuses | Where-Object { 
            $_.state.waiting.reason -eq "CrashLoopBackOff" 
        } 
    } | ForEach-Object { 
        "Namespace: $($_.metadata.namespace), Pod: $($_.metadata.name)" 
    }

    if ($crashLoopPods) {
        Write-Host "✗ Found CrashLoopBackOff pods:" -ForegroundColor Red
        $crashLoopPods | ForEach-Object { Write-Host "  $_" -ForegroundColor Red }
        
        # Get logs for each problematic pod
        $crashLoopPods | ForEach-Object {
            $podInfo = $_ -split ", "
            $namespace = ($podInfo[0] -split ": ")[1]
            $podName = ($podInfo[1] -split ": ")[1]
            
            Write-Host "`nLogs for $podName in $namespace (current):" -ForegroundColor Yellow
            kubectl logs $podName -n $namespace
            
            Write-Host "`nLogs for $podName in $namespace (previous):" -ForegroundColor Yellow
            kubectl logs $podName -n $namespace --previous
        }
    } else {
        Write-Host "✓ No CrashLoopBackOff pods found" -ForegroundColor Green
    }
} catch {
    Write-Host "✗ Error checking for CrashLoopBackOff pods" -ForegroundColor Red
}

# Check for ImagePullBackOff pods
Write-Host "`n4. Checking for ImagePullBackOff pods..." -ForegroundColor Cyan
try {
    $imagePullPods = kubectl get pods --all-namespaces -o json | ConvertFrom-Json | Select-Object -ExpandProperty items | Where-Object { 
        $_.status.containerStatuses | Where-Object { 
            $_.state.waiting.reason -eq "ImagePullBackOff" 
        } 
    } | ForEach-Object { 
        "Namespace: $($_.metadata.namespace), Pod: $($_.metadata.name)" 
    }

    if ($imagePullPods) {
        Write-Host "✗ Found ImagePullBackOff pods:" -ForegroundColor Red
        $imagePullPods | ForEach-Object { Write-Host "  $_" -ForegroundColor Red }
        
        # Describe pods with ImagePullBackOff
        $imagePullPods | ForEach-Object {
            $podInfo = $_ -split ", "
            $namespace = ($podInfo[0] -split ": ")[1]
            $podName = ($podInfo[1] -split ": ")[1]
            
            Write-Host "`nDescription for $podName in $namespace:" -ForegroundColor Yellow
            kubectl describe pod $podName -n $namespace | Select-String -Pattern "ImagePullBackOff|Failed|Error"
        }
    } else {
        Write-Host "✓ No ImagePullBackOff pods found" -ForegroundColor Green
    }
} catch {
    Write-Host "✗ Error checking for ImagePullBackOff pods" -ForegroundColor Red
}

# Check for pending pods
Write-Host "`n5. Checking for pending pods..." -ForegroundColor Cyan
try {
    $pendingPods = kubectl get pods --all-namespaces --field-selector=status.phase=Pending -o wide 2>$null
    if ($pendingPods -match "No resources found") {
        Write-Host "✓ No pending pods found" -ForegroundColor Green
    } else {
        Write-Host "⚠ Found pending pods:" -ForegroundColor Yellow
        Write-Host $pendingPods
    }
} catch {
    Write-Host "✗ Error checking for pending pods" -ForegroundColor Red
}

# Check for todo-app namespace
Write-Host "`n6. Checking todo-app namespace..." -ForegroundColor Cyan
try {
    $namespaceExists = kubectl get namespace todo-app 2>$null
    if ($LASTEXITCODE -eq 0) {
        Write-Host "✓ todo-app namespace exists" -ForegroundColor Green
        
        # Check pods in todo-app namespace
        Write-Host "`n7. Checking pods in todo-app namespace..." -ForegroundColor Cyan
        $pods = kubectl get pods -n todo-app 2>$null
        Write-Host $pods
        
        # Check deployments in todo-app namespace
        Write-Host "`n8. Checking deployments in todo-app namespace..." -ForegroundColor Cyan
        $deployments = kubectl get deployments -n todo-app 2>$null
        Write-Host $deployments
        
        # Check services in todo-app namespace
        Write-Host "`n9. Checking services in todo-app namespace..." -ForegroundColor Cyan
        $services = kubectl get services -n todo-app 2>$null
        Write-Host $services
        
        # Check events in todo-app namespace
        Write-Host "`n10. Checking recent events in todo-app namespace..." -ForegroundColor Cyan
        $events = kubectl get events -n todo-app --sort-by='.lastTimestamp' 2>$null
        Write-Host $events
    } else {
        Write-Host "✗ todo-app namespace does not exist" -ForegroundColor Red
    }
} catch {
    Write-Host "✗ Error checking todo-app namespace" -ForegroundColor Red
}

Write-Host "`nDiagnostic complete!" -ForegroundColor Green