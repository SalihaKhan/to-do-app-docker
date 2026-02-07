@echo off
setlocal enabledelayedexpansion

echo Creating Todo App Namespace...
kubectl create namespace todo-app --dry-run=client -o yaml | kubectl apply -f -

echo Applying secrets...
kubectl apply -f ./k8s/secrets.yaml

echo Applying updated deployment with secrets...
kubectl apply -f ./k8s\combined-deployment-with-secrets.yaml

echo Waiting for deployments to be ready...
kubectl wait --for=condition=ready pod -l app=backend -n todo-app --timeout=180s
kubectl wait --for=condition=ready pod -l app=frontend -n todo-app --timeout=180s

echo Displaying deployment status...
kubectl get deployments -n todo-app
kubectl get services -n todo-app
kubectl get pods -n todo-app

echo Deployment with secrets completed successfully!
pause