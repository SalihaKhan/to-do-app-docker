Write-Host "Creating Todo App Namespace..." -ForegroundColor Green
kubectl create namespace todo-app --dry-run=client -o yaml | kubectl apply -f -

Write-Host "Applying secrets..." -ForegroundColor Green
kubectl apply -f ./k8s/secrets.yaml

Write-Host "Applying updated deployment with secrets..." -ForegroundColor Green
kubectl apply -f ./k8s/combined-deployment-with-secrets.yaml

Write-Host "Waiting for deployments to be ready..." -ForegroundColor Green
kubectl wait --for=condition=ready pod -l app=backend -n todo-app --timeout=180s
kubectl wait --for=condition=ready pod -l app=frontend -n todo-app --timeout=180s

Write-Host "Displaying deployment status..." -ForegroundColor Green
kubectl get deployments -n todo-app
kubectl get services -n todo-app
kubectl get pods -n todo-app

Write-Host "Deployment with secrets completed successfully!" -ForegroundColor Green