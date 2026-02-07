# PowerShell script to deploy the Todo AI Chatbot to a local Kubernetes cluster using Minikube and Helm

Write-Host "Starting deployment of Todo AI Chatbot to Kubernetes..." -ForegroundColor Green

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

# Navigate to Helm chart directory
Set-Location "k8s/helm/todo-app"

Write-Host "Deploying application with Helm..." -ForegroundColor Yellow

# Install/upgrade the Helm release
helm upgrade --install todo-app . --namespace todo-app --create-namespace --timeout=10m

if ($LASTEXITCODE -eq 0) {
    Write-Host "Application deployed successfully!" -ForegroundColor Green
    
    # Show deployment status
    kubectl get pods -n todo-app
    kubectl get services -n todo-app
    
    # Get the frontend service URL
    $frontendService = kubectl get svc todo-frontend -n todo-app -o jsonpath='{.status.loadBalancer.ingress[0].ip}'
    
    if ([string]::IsNullOrEmpty($frontendService)) {
        # If LoadBalancer IP is not available, use minikube service command
        $frontendService = minikube service todo-frontend -n todo-app --url
        Write-Host "Application is available at: $frontendService" -ForegroundColor Green
    } else {
        Write-Host "Application is available at: http://$frontendService:3000" -ForegroundColor Green
    }
    
    Write-Host ""
    Write-Host "To access the application, you can also run:" -ForegroundColor Yellow
    Write-Host "  minikube service todo-frontend -n todo-app"
    Write-Host ""
    Write-Host "To view application logs:" -ForegroundColor Yellow
    Write-Host "  kubectl logs -f deployment/todo-backend -n todo-app"
    Write-Host "  kubectl logs -f deployment/todo-frontend -n todo-app"
    Write-Host ""
    Write-Host "To delete the deployment:" -ForegroundColor Yellow
    Write-Host "  helm uninstall todo-app -n todo-app"
    Write-Host "  kubectl delete namespace todo-app"
} else {
    Write-Host "Deployment failed. Please check the error messages above." -ForegroundColor Red
    exit 1
}