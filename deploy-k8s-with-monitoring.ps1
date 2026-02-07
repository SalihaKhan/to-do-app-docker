# PowerShell script to deploy the Todo AI Chatbot with enhanced health checks and monitoring

Write-Host "Starting deployment of Todo AI Chatbot with enhanced health checks and monitoring..." -ForegroundColor Green

# Check if minikube is running
$minikubeStatus = minikube status 2>$null
if ($LASTEXITCODE -ne 0) {
    Write-Host "Starting Minikube..." -ForegroundColor Yellow
    minikube start --driver=docker

    if ($LASTEXITCODE -ne 0) {
        Write-Host "Failed to start Minikube. Please ensure Docker is running." -ForegroundColor Red
        exit 1
    }
} else {
    Write-Host "Minikube is already running." -ForegroundColor Green
}

# Enable ingress addon if needed
minikube addons enable ingress

# Set Docker environment to use Minikube's Docker daemon
minikube -p minikube docker-env | Invoke-Expression

Write-Host "Building Docker images..." -ForegroundColor Yellow

# Build backend image
Write-Host "Building backend image..." -ForegroundColor Cyan
Set-Location "../backend"
docker build -t todo-backend:latest .
if ($LASTEXITCODE -ne 0) {
    Write-Host "Failed to build backend image." -ForegroundColor Red
    exit 1
}
Set-Location ".."

# Build frontend image
Write-Host "Building frontend image..." -ForegroundColor Cyan
Set-Location "frontend"
docker build -t todo-frontend:latest .
if ($LASTEXITCODE -ne 0) {
    Write-Host "Failed to build frontend image." -ForegroundColor Red
    exit 1
}
Set-Location ".."

Write-Host "Docker images built successfully." -ForegroundColor Green

# Apply the complete deployment with monitoring
Write-Host "Applying complete deployment with health checks and monitoring..." -ForegroundColor Yellow
kubectl apply -f "k8s/complete-deployment-with-monitoring.yaml"

if ($LASTEXITCODE -ne 0) {
    Write-Host "Failed to apply deployment." -ForegroundColor Red
    exit 1
}

Write-Host "Waiting for deployments to be ready..." -ForegroundColor Yellow

# Wait for deployments to be ready
$timeout = 300  # 5 minutes timeout
$elapsed = 0
while ($elapsed -lt $timeout) {
    $backendReady = kubectl get deployment backend-deployment -n todo-app -o jsonpath='{.status.readyReplicas}' 2>$null
    $frontendReady = kubectl get deployment frontend-deployment -n todo-app -o jsonpath='{.status.readyReplicas}' 2>$null
    $postgresReady = kubectl get deployment postgres-deployment -n todo-app -o jsonpath='{.status.readyReplicas}' 2>$null
    
    if ($backendReady -eq 1 -and $frontendReady -eq 2 -and $postgresReady -eq 1) {
        Write-Host "All deployments are ready!" -ForegroundColor Green
        break
    } else {
        Write-Host "Waiting for deployments to be ready... (Backend: $backendReady/1, Frontend: $frontendReady/2, Postgres: $postgresReady/1)" -ForegroundColor Yellow
        Start-Sleep -Seconds 10
        $elapsed += 10
    }
}

if ($elapsed -ge $timeout) {
    Write-Host "Timeout waiting for deployments to be ready." -ForegroundColor Red
}

# Show deployment status
Write-Host "`nDeployment Status:" -ForegroundColor Cyan
kubectl get pods -n todo-app
kubectl get services -n todo-app
kubectl get deployments -n todo-app
kubectl get cronjobs -n todo-app

# Check for any issues
Write-Host "`nChecking for potential issues..." -ForegroundColor Cyan
$crashLoopPods = kubectl get pods -n todo-app --field-selector=status.phase==Running -o json | ConvertFrom-Json | Select-Object -ExpandProperty items | Where-Object { $_.status.containerStatuses | Where-Object { $_.state.waiting.reason -eq "CrashLoopBackOff" } } | ForEach-Object { $_.metadata.name }

if ($crashLoopPods) {
    Write-Host "CRASHLOOPBACKOFF detected in pods: $crashLoopPods" -ForegroundColor Red
    foreach ($pod in $crashLoopPods) {
        Write-Host "Previous logs for $pod:" -ForegroundColor Red
        kubectl logs -n todo-app $pod --previous
    }
} else {
    Write-Host "No CrashLoopBackOff pods detected." -ForegroundColor Green
}

# Get the frontend service URL
$frontendService = kubectl get svc frontend-service -n todo-app -o jsonpath='{.status.loadBalancer.ingress[0].ip}' 2>$null

if ([string]::IsNullOrEmpty($frontendService)) {
    # If LoadBalancer IP is not available, use minikube service command
    try {
        $frontendService = minikube service frontend-service -n todo-app --url 2>$null
        Write-Host "Application is available at: $frontendService" -ForegroundColor Green
    } catch {
        Write-Host "Could not determine service URL. The application may still be starting." -ForegroundColor Yellow
    }
} else {
    Write-Host "Application is available at: http://$frontendService:3000" -ForegroundColor Green
}

Write-Host ""
Write-Host "Monitoring is enabled with the following:" -ForegroundColor Yellow
Write-Host "  - Health checks with readiness, liveness, and startup probes"
Write-Host "  - Network policies for secure communication"
Write-Host "  - Pod Disruption Budgets for high availability"
Write-Host "  - CronJob monitoring every 5 minutes for CrashLoopBackOff and ImagePullBackOff"
Write-Host ""
Write-Host "To access the application, you can also run:" -ForegroundColor Yellow
Write-Host "  minikube service frontend-service -n todo-app"
Write-Host ""
Write-Host "To view application logs:" -ForegroundColor Yellow
Write-Host "  kubectl logs -f deployment/backend-deployment -n todo-app"
Write-Host "  kubectl logs -f deployment/frontend-deployment -n todo-app"
Write-Host ""
Write-Host "To view monitoring logs:" -ForegroundColor Yellow
Write-Host "  kubectl get jobs -n todo-app"
Write-Host "  kubectl logs -l job-name=<job-name> -n todo-app"
Write-Host ""
Write-Host "To delete the deployment:" -ForegroundColor Yellow
Write-Host "  kubectl delete -f k8s/complete-deployment-with-monitoring.yaml"
Write-Host ""

Write-Host "Deployment completed successfully with enhanced health checks and monitoring!" -ForegroundColor Green