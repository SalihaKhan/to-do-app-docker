# PowerShell script to validate containers by running them locally and confirming connectivity

Write-Host "Validating container images by running them locally..." -ForegroundColor Green

# Run the backend container
Write-Host "Starting backend container..." -ForegroundColor Yellow
docker run -d --name todo-backend-test -p 8000:8000 todo-backend:latest

# Wait a moment for the backend to start
Start-Sleep -Seconds 10

# Check if the backend container is running
$backendContainer = docker ps -q -f name=todo-backend-test
if ($backendContainer) {
    Write-Host "✓ Backend container is running" -ForegroundColor Green
} else {
    Write-Host "✗ Backend container failed to start" -ForegroundColor Red
    docker logs todo-backend-test
    exit 1
}

# Run the frontend container
Write-Host "Starting frontend container..." -ForegroundColor Yellow
docker run -d --name todo-frontend-test -p 3000:3000 --env NEXT_PUBLIC_API_URL=http://localhost:8000 todo-frontend:latest

# Wait a moment for the frontend to start
Start-Sleep -Seconds 10

# Check if the frontend container is running
$frontendContainer = docker ps -q -f name=todo-frontend-test
if ($frontendContainer) {
    Write-Host "✓ Frontend container is running" -ForegroundColor Green
} else {
    Write-Host "✗ Frontend container failed to start" -ForegroundColor Red
    docker logs todo-frontend-test
    exit 1
}

# Test connectivity between containers
Write-Host "Testing connectivity..." -ForegroundColor Yellow

# Test backend
try {
    $backendResponse = Invoke-WebRequest -Uri "http://localhost:8000/" -Method GET -TimeoutSec 10
    if ($backendResponse.StatusCode -eq 200) {
        Write-Host "✓ Backend is responding (HTTP $($backendResponse.StatusCode))" -ForegroundColor Green
    } else {
        Write-Host "✗ Backend is not responding correctly (HTTP $($backendResponse.StatusCode))" -ForegroundColor Red
    }
} catch {
    Write-Host "✗ Backend is not responding correctly (Error: $($_.Exception.Message))" -ForegroundColor Red
}

# Test frontend
try {
    $frontendResponse = Invoke-WebRequest -Uri "http://localhost:3000/" -Method GET -TimeoutSec 10
    if ($frontendResponse.StatusCode -eq 200) {
        Write-Host "✓ Frontend is responding (HTTP $($frontendResponse.StatusCode))" -ForegroundColor Green
    } else {
        Write-Host "✗ Frontend is not responding correctly (HTTP $($frontendResponse.StatusCode))" -ForegroundColor Red
    }
} catch {
    Write-Host "✗ Frontend is not responding correctly (Error: $($_.Exception.Message))" -ForegroundColor Red
}

# Clean up - stop and remove the test containers
Write-Host "Stopping and removing test containers..." -ForegroundColor Yellow
docker stop todo-backend-test todo-frontend-test
docker rm todo-backend-test todo-frontend-test

Write-Host "Container validation completed!" -ForegroundColor Green