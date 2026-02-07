# PowerShell script for Helm upgrade and rollback operations

param(
    [Parameter(Mandatory=$true)]
    [ValidateSet("upgrade", "rollback")]
    [string]$Operation,

    [int]$Revision = 0
)

# Check if Helm is available
if (!(Get-Command helm -ErrorAction SilentlyContinue)) {
    Write-Host "Helm is not installed. Please install Helm before proceeding." -ForegroundColor Red
    exit 1
}

switch ($Operation) {
    "upgrade" {
        Write-Host "Upgrading Todo AI Chatbot Helm chart..." -ForegroundColor Yellow
        
        # Navigate to the Helm chart directory
        Set-Location "k8s/helm/todo-app"
        
        # Upgrade the Helm chart
        helm upgrade todo-app . --namespace todo-app --reuse-values --timeout=10m
        
        if ($LASTEXITCODE -eq 0) {
            Write-Host "Helm chart upgraded successfully!" -ForegroundColor Green
            Write-Host "Current release revision:" -ForegroundColor Yellow
            helm history todo-app -n todo-app
        } else {
            Write-Host "Failed to upgrade Helm chart. Please check the error messages above." -ForegroundColor Red
            exit 1
        }
    }
    
    "rollback" {
        Write-Host "Rolling back Todo AI Chatbot Helm chart..." -ForegroundColor Yellow
        
        if ($Revision -eq 0) {
            Write-Host "Please specify a revision number to rollback to. To see available revisions, run: helm history todo-app -n todo-app" -ForegroundColor Red
            exit 1
        }
        
        # Perform the rollback
        helm rollback todo-app $Revision --namespace todo-app --timeout=10m
        
        if ($LASTEXITCODE -eq 0) {
            Write-Host "Helm chart rolled back to revision $Revision successfully!" -ForegroundColor Green
            Write-Host "Current release status:" -ForegroundColor Yellow
            helm status todo-app -n todo-app
        } else {
            Write-Host "Failed to rollback Helm chart. Please check the error messages above." -ForegroundColor Red
            exit 1
        }
    }
}