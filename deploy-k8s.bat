#!/bin/bash

# Script to deploy the Todo AI Chatbot to a local Kubernetes cluster using Minikube and Helm

set -e  # Exit on any error

echo "Starting deployment of Todo AI Chatbot to Kubernetes..."

# Check if minikube is running
if ! minikube status &> /dev/null; then
    echo "Starting Minikube..."
    minikube start --driver=docker
    
    if [ $? -ne 0 ]; then
        echo "Failed to start Minikube. Please ensure Docker is running."
        exit 1
    fi
else
    echo "Minikube is already running."
fi

# Enable ingress addon if needed
minikube addons enable ingress

# Set Docker environment to use Minikube's Docker daemon
eval $(minikube -p minikube docker-env)

echo "Building Docker images..."

# Build backend image
echo "Building backend image..."
cd ../backend
docker build -t todo-backend:latest .
cd ..

# Build frontend image
echo "Building frontend image..."
cd frontend
docker build -t todo-frontend:latest .
cd ..

echo "Docker images built successfully."

# Navigate to Helm chart directory
cd k8s/helm/todo-app

echo "Deploying application with Helm..."

# Install/upgrade the Helm release
helm upgrade --install todo-app . --namespace todo-app --create-namespace --timeout=10m

if [ $? -eq 0 ]; then
    echo "Application deployed successfully!"
    
    # Show deployment status
    kubectl get pods -n todo-app
    kubectl get services -n todo-app
    
    # Get the frontend service URL
    FRONTEND_SERVICE=$(kubectl get svc todo-frontend -n todo-app -o jsonpath='{.status.loadBalancer.ingress[0].ip}')
    
    if [ -z "$FRONTEND_SERVICE" ]; then
        # If LoadBalancer IP is not available, use minikube service command
        FRONTEND_SERVICE=$(minikube service todo-frontend -n todo-app --url)
        echo "Application is available at: $FRONTEND_SERVICE"
    else
        echo "Application is available at: http://$FRONTEND_SERVICE:3000"
    fi
    
    echo ""
    echo "To access the application, you can also run:"
    echo "  minikube service todo-frontend -n todo-app"
    echo ""
    echo "To view application logs:"
    echo "  kubectl logs -f deployment/todo-backend -n todo-app"
    echo "  kubectl logs -f deployment/todo-frontend -n todo-app"
    echo ""
    echo "To delete the deployment:"
    echo "  helm uninstall todo-app -n todo-app"
    echo "  kubectl delete namespace todo-app"
else
    echo "Deployment failed. Please check the error messages above."
    exit 1
fi