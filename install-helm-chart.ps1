# PowerShell script to install the Helm chart for Todo AI Chatbot

Write-Host "Installing Todo AI Chatbot Helm chart..." -ForegroundColor Green

# Check if Helm is available
if (!(Get-Command helm -ErrorAction SilentlyContinue)) {
    Write-Host "Helm is not installed. Please install Helm before proceeding." -ForegroundColor Red
    exit 1
}

# Check if kubectl is available
if (!(Get-Command kubectl -ErrorAction SilentlyContinue)) {
    Write-Host "kubectl is not installed. Please install kubectl before proceeding." -ForegroundColor Red
    exit 1
}

# Navigate to the Helm chart directory
Set-Location "k8s/helm/todo-app"

# Install the Helm chart
helm upgrade --install todo-app . --namespace todo-app --create-namespace --timeout=10m

if ($LASTEXITCODE -eq 0) {
    Write-Host "Helm chart installed successfully!" -ForegroundColor Green
    Write-Host "To check the status of your release, run: helm status todo-app -n todo-app" -ForegroundColor Yellow
    Write-Host "To see the deployed resources, run: kubectl get all -n todo-app" -ForegroundColor Yellow
} else {
    Write-Host "Failed to install Helm chart. Please check the error messages above." -ForegroundColor Red
    exit 1
}