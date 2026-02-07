@echo off
setlocal enabledelayedexpansion

if "%1"=="" (
    echo Usage: %0 [upgrade^|rollback] [revision_number_for_rollback]
    exit /b 1
)

set OPERATION=%1
set REVISION=%2

REM Check if Helm is available
helm version >nul 2>&1
if errorlevel 1 (
    echo Helm is not installed. Please install Helm before proceeding.
    exit /b 1
)

if "%OPERATION%"=="upgrade" (
    echo Upgrading Todo AI Chatbot Helm chart...
    
    REM Navigate to the Helm chart directory
    cd k8s\helm\todo-app
    
    REM Upgrade the Helm chart
    helm upgrade todo-app . --namespace todo-app --reuse-values --timeout=10m
    
    if !errorlevel! equ 0 (
        echo Helm chart upgraded successfully!
        echo Current release revision:
        helm history todo-app -n todo-app
    ) else (
        echo Failed to upgrade Helm chart. Please check the error messages above.
        exit /b 1
    )
) else if "%OPERATION%"=="rollback" (
    if "%REVISION%"=="" (
        echo Please specify a revision number to rollback to.
        echo To see available revisions, run: helm history todo-app -n todo-app
        exit /b 1
    )
    
    echo Rolling back Todo AI Chatbot Helm chart to revision %REVISION%...
    
    REM Perform the rollback
    helm rollback todo-app %REVISION% --namespace todo-app --timeout=10m
    
    if !errorlevel! equ 0 (
        echo Helm chart rolled back to revision %REVISION% successfully!
        echo Current release status:
        helm status todo-app -n todo-app
    ) else (
        echo Failed to rollback Helm chart. Please check the error messages above.
        exit /b 1
    )
) else (
    echo Invalid operation. Use 'upgrade' or 'rollback'.
    exit /b 1
)