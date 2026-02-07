# Kubernetes Deployment for Todo AI Chatbot

This guide explains how to deploy the Todo AI Chatbot application to a local Kubernetes cluster using Minikube and Helm.

## Prerequisites

Before deploying the application, ensure you have the following tools installed:

- [Docker Desktop](https://www.docker.com/products/docker-desktop/) (with the daemon running)
- [kubectl](https://kubernetes.io/docs/tasks/tools/install-kubectl/) - Kubernetes command-line tool
- [minikube](https://minikube.sigs.k8s.io/docs/start/) - Local Kubernetes environment
- [Helm](https://helm.sh/docs/intro/install/) - Kubernetes package manager

## Quick Deployment

For a quick deployment, run the PowerShell script:

```powershell
.\deploy-k8s.ps1
```

Or the batch script:

```bash
.\deploy-k8s.bat
```

## Manual Deployment Steps

### 1. Start Minikube

First, start your local Kubernetes cluster:

```bash
minikube start --driver=docker
```

Enable the ingress addon if needed:

```bash
minikube addons enable ingress
```

### 2. Set Docker Environment

Configure Docker to use Minikube's Docker daemon so that locally built images are available in the cluster:

```bash
# On Windows with PowerShell
minikube -p minikube docker-env | Invoke-Expression

# On Windows with Command Prompt
FOR /f "tokens=*" %i IN ('minikube -p minikube docker-env') DO @%i

# On Linux/macOS
eval $(minikube -p minikube docker-env)
```

### 3. Build Docker Images

Build the Docker images for both frontend and backend:

```bash
# Build backend image
cd backend
docker build -t todo-backend:latest .
cd ..

# Build frontend image
cd frontend
docker build -t todo-frontend:latest .
cd ..
```

### 4. Deploy with Helm

Navigate to the Helm chart directory and deploy the application:

```bash
cd k8s/helm/todo-app
helm upgrade --install todo-app . --namespace todo-app --create-namespace --timeout=10m
```

### 5. Access the Application

Once deployed, you can access the application in one of these ways:

#### Option 1: Get the service URL
```bash
minikube service todo-frontend -n todo-app
```

#### Option 2: Use minikube tunnel (in a separate terminal)
```bash
minikube tunnel
```
Then access the application at the LoadBalancer IP shown by:
```bash
kubectl get svc todo-frontend -n todo-app
```

## Application Architecture

The deployed application consists of:

1. **Frontend**: Next.js application running on port 3000
2. **Backend**: FastAPI application running on port 8000
3. **Database**: PostgreSQL database running on port 5432

## Configuration

The application can be configured using the `values.yaml` file in the Helm chart. Key configurable values include:

- Number of replicas for each service
- Docker image repositories and tags
- Environment variables for each service
- Service types and ports

## Monitoring and Logging

To monitor the application:

```bash
# View all resources in the todo-app namespace
kubectl get all -n todo-app

# View logs for the backend
kubectl logs -f deployment/todo-backend -n todo-app

# View logs for the frontend
kubectl logs -f deployment/todo-frontend -n todo-app

# Get detailed information about a specific pod
kubectl describe pod <pod-name> -n todo-app
```

## Scaling

To scale the application:

```bash
# Scale the backend to 3 replicas
kubectl scale deployment todo-backend --replicas=3 -n todo-app

# Scale the frontend to 2 replicas
kubectl scale deployment todo-frontend --replicas=2 -n todo-app
```

## Updating

To update the application with new configuration or images:

1. Update the `values.yaml` file or rebuild Docker images as needed
2. Run the Helm upgrade command again:

```bash
helm upgrade --install todo-app . --namespace todo-app --create-namespace
```

## Cleanup

To remove the application and namespace:

```bash
# Uninstall the Helm release
helm uninstall todo-app -n todo-app

# Or delete the entire namespace
kubectl delete namespace todo-app
```

## Troubleshooting

### Common Issues

1. **Images not found**: Ensure you've built the Docker images using Minikube's Docker environment
2. **LoadBalancer IP stuck at `<pending>`**: Run `minikube tunnel` in a separate terminal to assign external IPs
3. **Application not responding**: Check the logs for both frontend and backend services
4. **Database connection errors**: Verify that the PostgreSQL pod is running and accessible

### Useful Commands

```bash
# Check status of all pods
kubectl get pods -n todo-app

# Port forward to access services directly
kubectl port-forward service/todo-frontend 3000:3000 -n todo-app

# Check events in the namespace
kubectl get events -n todo-app --sort-by='.lastTimestamp'
```

## Development Workflow

For development, you can use the Kubernetes manifests directly instead of Helm:

```bash
# Apply all manifests
kubectl apply -f k8s/namespace.yaml
kubectl apply -f k8s/postgres-manifest.yaml
kubectl apply -f k8s/backend-manifest.yaml
kubectl apply -f k8s/frontend-manifest.yaml

# Delete all resources
kubectl delete -f k8s/frontend-manifest.yaml
kubectl delete -f k8s/backend-manifest.yaml
kubectl delete -f k8s/postgres-manifest.yaml
kubectl delete -f k8s/namespace.yaml
```