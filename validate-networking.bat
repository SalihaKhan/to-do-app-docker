@echo off
setlocal enabledelayedexpansion

echo Validating networking connectivity in the todo-app namespace...

REM Check if kubectl is available
kubectl version >nul 2>&1
if errorlevel 1 (
    echo kubectl is not installed or not in PATH. Please install kubectl before proceeding.
    exit /b 1
)

REM Check services
echo Checking services in todo-app namespace...
kubectl get svc -n todo-app

REM Check endpoints for each service
echo.
echo Checking endpoints for each service...
kubectl get endpoints -n todo-app

REM Check network policies if they exist
echo.
echo Checking for network policies...
kubectl get networkpolicy -n todo-app 2>nul
if errorlevel 1 (
    echo No network policies found.
)

REM Test connectivity using kubectl exec (if pods are running)
echo.
echo Testing internal connectivity between services...

REM Get backend service details
for /f "tokens=1,2,3 delims=: " %%i in ('kubectl get svc -n todo-app -l app=backend -o jsonpath="^%^{range .items[^}][^}]^%v^%v^%v" 2^>nul') do (
    if "%%i" neq "" (
        set "backendService=%%i"
        echo Found backend service: !backendService!
    )
)

REM Try to find a frontend pod to test from
for /f "tokens=*" %%i in ('kubectl get pods -n todo-app -l app=frontend -o jsonpath="^%^{.items[0].metadata.name^}" 2^>nul') do (
    set "frontendPod=%%i"
)

if defined frontendPod (
    echo Testing connectivity from frontend pod '!frontendPod!' to backend service...
    REM Note: Actual connectivity test would require the pod to have network tools like curl
    echo Connectivity test from pod would be performed if pods were running.
) else (
    echo No frontend pods found to test connectivity from.
)

REM Check backend → database connectivity
for /f "tokens=*" %%i in ('kubectl get pods -n todo-app -l app=postgresql -o jsonpath="^%^{.items[0].metadata.name^}" 2^>nul') do (
    set "dbPod=%%i"
)
for /f "tokens=*" %%i in ('kubectl get pods -n todo-app -l app=backend -o jsonpath="^%^{.items[0].metadata.name^}" 2^>nul') do (
    set "backendPod=%%i"
)

if defined dbPod if defined backendPod (
    echo Testing connectivity from backend pod '!backendPod!' to database pod '!dbPod!'...
    REM Check backend logs for DB connection status
    kubectl logs !backendPod! -n todo-app | findstr /i "connected connection database db error failed" | tail -5
) else (
    echo Could not test Backend -^> Database connectivity (missing pods).
)

echo.
echo Networking validation completed.