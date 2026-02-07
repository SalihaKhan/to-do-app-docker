# PowerShell script to build container images for the Todo AI Chatbot

Write-Host "Building container images for Todo AI Chatbot..." -ForegroundColor Green

# Build backend image
Write-Host "Building backend image..." -ForegroundColor Yellow
Set-Location "../backend"
docker build -t todo-backend:latest .
if ($LASTEXITCODE -eq 0) {
    Write-Host "✓ Backend image built successfully" -ForegroundColor Green
} else {
    Write-Host "✗ Failed to build backend image" -ForegroundColor Red
    exit 1
}
Set-Location ".."

# Build frontend image
Write-Host "Building frontend image..." -ForegroundColor Yellow
Set-Location "frontend"
docker build -t todo-frontend:latest .
if ($LASTEXITCODE -eq 0) {
    Write-Host "✓ Frontend image built successfully" -ForegroundColor Green
} else {
    Write-Host "✗ Failed to build frontend image" -ForegroundColor Red
    exit 1
}
Set-Location ".."

Write-Host "" -ForegroundColor White
Write-Host "Container images built successfully!" -ForegroundColor Green
Write-Host "Images created:" -ForegroundColor White
Write-Host "- todo-backend:latest" -ForegroundColor White
Write-Host "- todo-frontend:latest" -ForegroundColor White
Write-Host "" -ForegroundColor White
Write-Host "These images are tagged appropriately for use with the Kubernetes deployment." -ForegroundColor White