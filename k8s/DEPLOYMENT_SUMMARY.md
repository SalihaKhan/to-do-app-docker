# Kubernetes Deployments for Todo Application

This document outlines the Kubernetes deployments created for the frontend and backend services of the Todo application.

## Frontend Deployment

- **Name**: frontend-deployment
- **Namespace**: todo-app
- **Replicas**: 2 (as requested)
- **Image**: todo-frontend:latest
- **Port**: 3000
- **Service Type**: LoadBalancer (externally accessible)

### Resource Configuration
- **Requests**: 
  - Memory: 128Mi
  - CPU: 100m
- **Limits**:
  - Memory: 256Mi
  - CPU: 200m

### Health Checks
- **Readiness Probe**: HTTP GET on / path, port 3000
  - Initial delay: 10 seconds
  - Period: 5 seconds
- **Liveness Probe**: HTTP GET on / path, port 3000
  - Initial delay: 30 seconds
  - Period: 10 seconds

## Backend Deployment

- **Name**: backend-deployment
- **Namespace**: todo-app
- **Replicas**: 1 (as requested)
- **Image**: todo-backend:latest
- **Port**: 8000
- **Service Type**: ClusterIP (internal access only)

### Resource Configuration
- **Requests**: 
  - Memory: 256Mi
  - CPU: 200m
- **Limits**:
  - Memory: 512Mi
  - CPU: 500m

### Health Checks
- **Readiness Probe**: HTTP GET on /health path, port 8000
  - Initial delay: 10 seconds
  - Period: 5 seconds
- **Liveness Probe**: HTTP GET on /health path, port 8000
  - Initial delay: 30 seconds
  - Period: 10 seconds

## Service Configuration

### Frontend Service
- Exposes the frontend application externally via LoadBalancer
- Maps port 3000 internally to port 3000 externally

### Backend Service
- Exposes the backend application internally via ClusterIP
- Maps port 8000 internally to port 8000 externally
- Used by frontend to communicate with backend

## Deployment Files

Three files have been created with the same configurations:

1. `updated-frontend-deployment.yaml` - Contains only the frontend deployment
2. `updated-backend-deployment.yaml` - Contains only the backend deployment
3. `combined-deployment.yaml` - Contains both frontend and backend deployments
4. Updated Helm chart values and templates in `k8s/helm/todo-app/`

## Usage

To deploy using the combined file:
```bash
kubectl apply -f combined-deployment.yaml
```

To deploy using Helm (recommended):
```bash
helm upgrade --install todo-app k8s/helm/todo-app --namespace todo-app --create-namespace
```