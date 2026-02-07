# PowerShell script to optimize resources - recommend CPU/memory limits and suggest replica scaling

Write-Host "Analyzing resource usage for optimization recommendations..." -ForegroundColor Green

# Check if kubectl is available
if (!(Get-Command kubectl -ErrorAction SilentlyContinue)) {
    Write-Host "kubectl is not installed or not in PATH. Please install kubectl before proceeding." -ForegroundColor Red
    exit 1
}

# Get current resource usage
Write-Host "Current resource requests and limits in the todo-app namespace:" -ForegroundColor Yellow
kubectl describe pods -n todo-app

Write-Host ""
Write-Host "Current resource usage in the todo-app namespace:" -ForegroundColor Yellow
kubectl top pods -n todo-app

Write-Host ""
Write-Host "Analyzing resource optimization opportunities..." -ForegroundColor Yellow

# Get pod details to analyze resource configuration
$pods = kubectl get pods -n todo-app -o json | ConvertFrom-Json | ForEach-Object { $_.items }

foreach ($pod in $pods) {
    Write-Host "Analyzing pod: $($pod.metadata.name)" -ForegroundColor Cyan
    
    foreach ($container in $pod.spec.containers) {
        Write-Host "  Container: $($container.name)" -ForegroundColor Cyan
        
        if ($container.resources.requests) {
            Write-Host "    Requests: "
            if ($container.resources.requests.memory) { Write-Host "      Memory: $($container.resources.requests.memory)" }
            if ($container.resources.requests.cpu) { Write-Host "      CPU: $($container.resources.requests.cpu)" }
        }
        
        if ($container.resources.limits) {
            Write-Host "    Limits: "
            if ($container.resources.limits.memory) { Write-Host "      Memory: $($container.resources.limits.memory)" }
            if ($container.resources.limits.cpu) { Write-Host "      CPU: $($container.resources.limits.cpu)" }
        }
        
        Write-Host ""
    }
}

Write-Host "Resource Optimization Recommendations:" -ForegroundColor Green
Write-Host "1. Based on typical usage patterns for similar applications:" -ForegroundColor White
Write-Host "   - Backend: Increase memory limit to 1Gi if processing large requests" -ForegroundColor White
Write-Host "   - Frontend: Memory limit of 512Mi should be sufficient for most use cases" -ForegroundColor White
Write-Host "2. For high-availability setups:" -ForegroundColor White
Write-Host "   - Scale frontend to 3+ replicas to handle increased load" -ForegroundColor White
Write-Host "   - Consider 2 backend replicas if the application supports it" -ForegroundColor White
Write-Host "3. Monitor actual usage with 'kubectl top pods' and adjust limits accordingly" -ForegroundColor White
Write-Host "4. Consider implementing Horizontal Pod Autoscaler (HPA) for dynamic scaling" -ForegroundColor White

Write-Host ""
Write-Host "To implement Horizontal Pod Autoscaler for frontend, use:"
Write-Host "kubectl autoscale deployment todo-frontend --cpu-percent=70 --min=2 --max=10 -n todo-app" -ForegroundColor Yellow

Write-Host ""
Write-Host "To implement Horizontal Pod Autoscaler for backend, use:"
Write-Host "kubectl autoscale deployment todo-backend --cpu-percent=70 --min=1 --max=5 -n todo-app" -ForegroundColor Yellow

Write-Host ""
Write-Host "Resource optimization analysis completed." -ForegroundColor Green