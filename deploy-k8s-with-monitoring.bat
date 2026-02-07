@echo off
REM Batch script to deploy the Todo AI Chatbot with enhanced health checks and monitoring

echo Starting deployment of Todo AI Chatbot with enhanced health checks and monitoring...

REM Check if minikube is running
for /f "tokens=*" %%i in ('minikube status ^| findstr "host"') do set minikube_status=%%i
if "%minikube_status%"=="" (
    echo Starting Minikube...
    minikube start --driver=docker
    if %errorlevel% neq 0 (
        echo Failed to start Minikube. Please ensure Docker is running.
        exit /b 1
    )
) else (
    echo Minikube is already running.
)

REM Enable ingress addon if needed
minikube addons enable ingress

REM Set Docker environment to use Minikube's Docker daemon
for /f "tokens=*" %%i in ('minikube -p minikube docker-env --shell powershell') do %%i

echo Building Docker images...

REM Build backend image
echo Building backend image...
cd ../backend
docker build -t todo-backend:latest .
if %errorlevel% neq 0 (
    echo Failed to build backend image.
    exit /b 1
)
cd ../

REM Build frontend image
echo Building frontend image...
cd frontend
docker build -t todo-frontend:latest .
if %errorlevel% neq 0 (
    echo Failed to build frontend image.
    exit /b 1
)
cd ../

echo Docker images built successfully.

REM Apply the complete deployment with monitoring
echo Applying complete deployment with health checks and monitoring...
kubectl apply -f "k8s/complete-deployment-with-monitoring.yaml"
if %errorlevel% neq 0 (
    echo Failed to apply deployment.
    exit /b 1
)

echo Waiting for deployments to be ready...

REM Wait for deployments to be ready
set timeout=300
set elapsed=0
:wait_loop
if %elapsed% geq %timeout% goto timeout

for /f %%i in ('kubectl get deployment backend-deployment -n todo-app -o jsonpath=^{.status.readyReplicas^}') do set backend_ready=%%i
for /f %%i in ('kubectl get deployment frontend-deployment -n todo-app -o jsonpath=^{.status.readyReplicas^}') do set frontend_ready=%%i
for /f %%i in ('kubectl get deployment postgres-deployment -n todo-app -o jsonpath=^{.status.readyReplicas^}') do set postgres_ready=%%i

if "%backend_ready%"=="1" if "%frontend_ready%"=="2" if "%postgres_ready%"=="1" (
    echo All deployments are ready!
    goto deployments_ready
)

echo Waiting for deployments to be ready... (Backend: %backend_ready%/1, Frontend: %frontend_ready%/2, Postgres: %postgres_ready%/1)
timeout /t 10 /nobreak >nul
set /a elapsed=%elapsed%+10
goto wait_loop

:timeout
echo Timeout waiting for deployments to be ready.

:deployments_ready
REM Show deployment status
echo.
echo Deployment Status:
kubectl get pods -n todo-app
kubectl get services -n todo-app
kubectl get deployments -n todo-app
kubectl get cronjobs -n todo-app

REM Check for any issues
echo.
echo Checking for potential issues...
for /f %%i in ('kubectl get pods -n todo-app --field-selector=status.phase^=^=Running -o json ^| jq -r ".items[] ^| select(.status.containerStatuses[] ^| .state.waiting ^| select(.reason ^== \"CrashLoopBackOff\")) ^| .metadata.name" 2^>nul') do (
    set crash_pod=%%i
    if defined crash_pod (
        echo CRASHLOOPBACKOFF detected in pod: !crash_pod!
        echo Previous logs for !crash_pod!:
        kubectl logs -n todo-app !crash_pod! --previous
    )
)

REM Get the frontend service URL
for /f %%i in ('kubectl get svc frontend-service -n todo-app -o jsonpath=^{.status.loadBalancer.ingress[0].ip^} 2^>nul') do set frontend_service=%%i

if "%frontend_service%"=="" (
    REM If LoadBalancer IP is not available, use minikube service command
    for /f %%i in ('minikube service frontend-service -n todo-app --url 2^>nul') do set frontend_service=%%i
    if defined frontend_service (
        echo Application is available at: %frontend_service%
    ) else (
        echo Could not determine service URL. The application may still be starting.
    )
) else (
    echo Application is available at: http://%frontend_service%:3000
)

echo.
echo Monitoring is enabled with the following:
echo   - Health checks with readiness, liveness, and startup probes
echo   - Network policies for secure communication
echo   - Pod Disruption Budgets for high availability
echo   - CronJob monitoring every 5 minutes for CrashLoopBackOff and ImagePullBackOff
echo.
echo To access the application, you can also run:
echo   minikube service frontend-service -n todo-app
echo.
echo To view application logs:
echo   kubectl logs -f deployment/backend-deployment -n todo-app
echo   kubectl logs -f deployment/frontend-deployment -n todo-app
echo.
echo To view monitoring logs:
echo   kubectl get jobs -n todo-app
echo   kubectl logs -l job-name=^<job-name^> -n todo-app
echo.
echo To delete the deployment:
echo   kubectl delete -f k8s/complete-deployment-with-monitoring.yaml
echo.

echo Deployment completed successfully with enhanced health checks and monitoring!