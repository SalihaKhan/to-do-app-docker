# Kubernetes Health Checks and Monitoring Setup

This document describes the health checks and monitoring implemented for the Todo AI Chatbot Kubernetes deployment.

## Health Checks Implemented

### 1. Startup Probes
- **Purpose**: Allow additional time for containers to start up
- **Backend**: HTTP GET `/health` on port 8000, with 30 attempts over 2.5 minutes
- **Frontend**: HTTP GET `/` on port 3000, with 30 attempts over 2.5 minutes
- **PostgreSQL**: Not applicable (uses exec probe instead)

### 2. Readiness Probes
- **Purpose**: Determine when a container is ready to serve traffic
- **Backend**: HTTP GET `/health` on port 8000
- **Frontend**: HTTP GET `/` on port 3000
- **PostgreSQL**: Execute `pg_isready` command

### 3. Liveness Probes
- **Purpose**: Determine when to restart a container
- **Backend**: HTTP GET `/health` on port 8000
- **Frontend**: HTTP GET `/` on port 3000
- **PostgreSQL**: Execute `pg_isready` command

## Monitoring Components

### 1. Continuous Monitoring (CronJob)
- **Schedule**: Every 5 minutes (`*/5 * * * *`)
- **Function**: Checks for CrashLoopBackOff and ImagePullBackOff conditions
- **Actions**: Reports affected pods and their logs

### 2. Network Policies
- **Security**: Restrict traffic between pods
- **Backend**: Accepts traffic only from frontend pods
- **Frontend**: Allows external traffic, sends traffic only to backend
- **PostgreSQL**: Accepts traffic only from backend pods

### 3. Pod Disruption Budgets (PDB)
- **Purpose**: Maintain desired number of available pods during disruptions
- **Backend**: Ensures at least 1 pod remains available
- **Frontend**: Ensures at least 1 pod remains available

## Common Issues Detected

### 1. CrashLoopBackOff
- **Cause**: Container crashes repeatedly after startup
- **Detection**: Monitored by the CronJob every 5 minutes
- **Diagnosis**: Check previous container logs for error details

### 2. ImagePullBackOff
- **Cause**: Unable to pull container image
- **Detection**: Monitored by the CronJob every 5 minutes
- **Common causes**: 
  - Invalid image name/tag
  - Private registry without credentials
  - Network connectivity issues

### 3. Pending Pods
- **Cause**: Insufficient resources or scheduling constraints
- **Diagnosis**: Check node resources and pod resource requests

## Deployment Commands

### Deploy with Monitoring
```bash
# PowerShell
.\deploy-k8s-with-monitoring.ps1

# Batch
deploy-k8s-with-monitoring.bat
```

### Run Diagnostic Check
```bash
# PowerShell
.\k8s-diagnostic.ps1
```

### View Monitoring Jobs
```bash
kubectl get jobs -n todo-app
kubectl get cronjobs -n todo-app
```

### View Monitoring Logs
```bash
kubectl logs -l job-name=<job-name> -n todo-app
```

## Troubleshooting Steps

1. **Check pod status**:
   ```bash
   kubectl get pods -n todo-app
   ```

2. **Check deployment status**:
   ```bash
   kubectl get deployments -n todo-app
   ```

3. **View pod logs**:
   ```bash
   kubectl logs <pod-name> -n todo-app
   kubectl logs <pod-name> -n todo-app --previous
   ```

4. **Describe pod for detailed information**:
   ```bash
   kubectl describe pod <pod-name> -n todo-app
   ```

5. **Check events**:
   ```bash
   kubectl get events -n todo-app --sort-by='.lastTimestamp'
   ```

## Resource Limits and Requests

- **Backend**:
  - Memory: Request 256Mi, Limit 512Mi
  - CPU: Request 200m, Limit 500m

- **Frontend**:
  - Memory: Request 128Mi, Limit 256Mi
  - CPU: Request 100m, Limit 200m

- **PostgreSQL**:
  - Memory: Request 256Mi, Limit 512Mi
  - CPU: Request 200m, Limit 500m