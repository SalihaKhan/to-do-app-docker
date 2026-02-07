# Todo AI Chatbot - Kubernetes Deployment Instructions

## Prerequisites

Before you can deploy the Todo AI Chatbot to Kubernetes, you need to ensure Docker Desktop is running on your system.

## Step-by-Step Deployment Guide

### 1. Start Docker Desktop
- Open Docker Desktop from your Windows Start menu
- Wait for it to fully start and show "Docker Desktop is running" in the system tray

### 2. Start Minikube
Open a PowerShell terminal as Administrator and run:
```powershell
minikube start --driver=docker
```

### 3. Set Docker Environment
In the same PowerShell terminal, run:
```powershell
minikube -p minikube docker-env | Invoke-Expression
```

### 4. Build Docker Images
From the project root directory, build the Docker images:
```powershell
# Build backend image
cd backend
docker build -t todo-backend:latest .
cd ..

# Build frontend image
cd frontend
docker build -t todo-frontend:latest .
cd ..
```

### 5. Deploy with Helm
Navigate to the Helm chart directory and deploy:
```powershell
cd k8s\helm\todo-app
helm upgrade --install todo-app . --namespace todo-app --create-namespace --timeout=10m
```

### 6. Access the Application
You can access the application in one of these ways:

Option 1: Get the service URL
```powershell
minikube service todo-frontend -n todo-app
```

Option 2: Use minikube tunnel (run in a separate terminal)
```powershell
minikube tunnel
```
Then access the application at the LoadBalancer IP shown by:
```powershell
kubectl get svc todo-frontend -n todo-app
```

## Alternative: Run the Deployment Script
Instead of performing the steps manually, you can run the deployment script:
```powershell
.\deploy-k8s.ps1
```

## Troubleshooting
- If you get permission errors, make sure you're running PowerShell as Administrator
- If images are not found, ensure you've built them using Minikube's Docker environment
- If the LoadBalancer IP remains pending, run `minikube tunnel` in a separate terminal

## Cleanup
To remove the deployment:
```powershell
helm uninstall todo-app -n todo-app
kubectl delete namespace todo-app
```

## Verification
After deployment, you can verify the application is running with:
```powershell
kubectl get pods -n todo-app
kubectl get services -n todo-app
```

The deployment is successful when all pods show STATUS as "Running" and the frontend service has an external IP assigned.