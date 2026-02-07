@echo off
setlocal enabledelayedexpansion

echo Analyzing resource usage for optimization recommendations...

REM Check if kubectl is available
kubectl version >nul 2>&1
if errorlevel 1 (
    echo kubectl is not installed or not in PATH. Please install kubectl before proceeding.
    exit /b 1
)

REM Get current resource usage
echo Current resource requests and limits in the todo-app namespace:
kubectl describe pods -n todo-app

echo.
echo Current resource usage in the todo-app namespace:
kubectl top pods -n todo-app

echo.
echo Analyzing resource optimization opportunities...

REM Get pod details to analyze resource configuration
for /f %%i in ('kubectl get pods -n todo-app -o jsonpath="^%^{.items[*].metadata.name^}"') do (
    echo Analyzing pod: %%i
    kubectl describe pod %%i -n todo-app | findstr /i "Requests Limits"
    echo.
)

echo Resource Optimization Recommendations:
echo 1. Based on typical usage patterns for similar applications:
echo    - Backend: Increase memory limit to 1Gi if processing large requests
echo    - Frontend: Memory limit of 512Mi should be sufficient for most use cases
echo 2. For high-availability setups:
echo    - Scale frontend to 3+ replicas to handle increased load
echo    - Consider 2 backend replicas if the application supports it
echo 3. Monitor actual usage with 'kubectl top pods' and adjust limits accordingly
echo 4. Consider implementing Horizontal Pod Autoscaler (HPA) for dynamic scaling

echo.
echo To implement Horizontal Pod Autoscaler for frontend, use:
echo kubectl autoscale deployment todo-frontend --cpu-percent=70 --min=2 --max=10 -n todo-app

echo.
echo To implement Horizontal Pod Autoscaler for backend, use:
echo kubectl autoscale deployment todo-backend --cpu-percent=70 --min=1 --max=5 -n todo-app

echo.
echo Resource optimization analysis completed.