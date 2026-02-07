@echo off
REM Script to create the todo-app namespace in Kubernetes

echo Checking if Kubernetes cluster is available...

REM Check if kubectl is available and cluster is accessible
kubectl cluster-info >nul 2>&1
if %errorlevel% == 0 (
    echo Kubernetes cluster is accessible!
    
    REM Check if the todo-app namespace already exists
    kubectl get namespace todo-app >nul 2>&1
    if %errorlevel% == 0 (
        echo Namespace 'todo-app' already exists.
        echo Updating labels on existing namespace...
        
        REM Patch the existing namespace with labels
        kubectl patch namespace todo-app -p "{""metadata"":{""labels"":{""name"":""todo-app"",""purpose"":""todo-application"",""environment"":""production""}}}"
    ) else (
        echo Creating namespace 'todo-app' with labels...
        
        REM Apply the namespace configuration
        kubectl apply -f .\k8s\namespace.yaml
    )
    
    echo.
    echo Verifying namespace configuration...
    kubectl describe namespace todo-app
    
    echo.
    echo Namespace 'todo-app' is ready!
) else (
    echo Kubernetes cluster is not accessible. Please start Minikube first:
    echo   minikube start --driver=docker
    echo.
    echo Make sure Docker Desktop is running before starting Minikube.
    exit /b 1
)