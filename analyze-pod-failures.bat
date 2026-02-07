@echo off
setlocal enabledelayedexpansion

echo Analyzing pod failures in the todo-app namespace...

REM Check if kubectl is available
kubectl version >nul 2>&1
if errorlevel 1 (
    echo kubectl is not installed or not in PATH. Please install kubectl before proceeding.
    exit /b 1
)

REM Get all pods in the todo-app namespace
echo Getting pods in todo-app namespace...
kubectl get pods -n todo-app

echo.
echo Checking for pods in crashloopbackoff or other error states...

REM Get pod status in JSON format and check for issues
for /f %%i in ('kubectl get pods -n todo-app -o json ^| findstr "phase"') do (
    set "line=%%i"
    if "!line!" neq "" (
        echo !line!
    )
)

REM Check for pods with restarts
echo.
echo Checking for pods with restarts...
kubectl get pods -n todo-app --field-selector=status.containerStatuses.restartCount-gt=0

REM Look for specific error patterns in backend logs
echo.
echo Checking backend logs for database connection errors...
for /f "tokens=1" %%i in ('kubectl get pods -n todo-app -l app=backend -o jsonpath="^%^{.items[*].metadata.name^}"') do (
    echo Checking logs for pod %%i
    kubectl logs %%i -n todo-app | findstr /i "database connection error ConnectionError OperationalError SQL DB"
)

REM Look for environment variable errors
echo.
echo Checking logs for environment variable errors...
for /f "tokens=1" %%i in ('kubectl get pods -n todo-app -l app=backend -o jsonpath="^%^{.items[*].metadata.name^}"') do (
    echo Checking logs for pod %%i
    kubectl logs %%i -n todo-app | findstr /i "env environment ENV missing undefined NoneType KeyError"
)

echo.
echo Pod failure analysis completed.