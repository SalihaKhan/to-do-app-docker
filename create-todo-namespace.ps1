# Script to create the todo-app namespace in Kubernetes

Write-Host "Checking if Kubernetes cluster is available..." -ForegroundColor Yellow

# Check if kubectl is available and cluster is accessible
try {
    $clusterInfo = kubectl cluster-info 2>$null
    if ($LASTEXITCODE -eq 0) {
        Write-Host "Kubernetes cluster is accessible!" -ForegroundColor Green
        
        # Check if the todo-app namespace already exists
        $namespaceExists = kubectl get namespace todo-app 2>$null
        if ($LASTEXITCODE -eq 0) {
            Write-Host "Namespace 'todo-app' already exists." -ForegroundColor Yellow
            Write-Host "Updating labels on existing namespace..." -ForegroundColor Cyan
            
            # Patch the existing namespace with labels
            kubectl patch namespace todo-app -p '{"metadata":{"labels":{"name":"todo-app","purpose":"todo-application","environment":"production"}}}'
        } else {
            Write-Host "Creating namespace 'todo-app' with labels..." -ForegroundColor Cyan
            
            # Apply the namespace configuration
            kubectl apply -f .\k8s\namespace.yaml
        }
        
        # Verify the namespace and its labels
        Write-Host "`nVerifying namespace configuration..." -ForegroundColor Yellow
        kubectl describe namespace todo-app
        
        Write-Host "`nNamespace 'todo-app' is ready!" -ForegroundColor Green
    } else {
        Write-Host "Kubernetes cluster is not accessible. Please start Minikube first:" -ForegroundColor Red
        Write-Host "  minikube start --driver=docker" -ForegroundColor White
        Write-Host "`nMake sure Docker Desktop is running before starting Minikube." -ForegroundColor Red
        exit 1
    }
} catch {
    Write-Host "Error occurred while checking Kubernetes cluster: $_" -ForegroundColor Red
    exit 1
}