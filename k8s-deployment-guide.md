# Kubernetes Deployment Guide for Todo AI Chatbot

## Prerequisites

Before deploying the Todo AI Chatbot to a local Kubernetes cluster, ensure you have the following tools installed:

1. **Docker Desktop** - Running and accessible
2. **kubectl** - Kubernetes command-line tool
3. **minikube** - Local Kubernetes environment
4. **helm** - Kubernetes package manager

## Step 1: Start Docker Desktop

Make sure Docker Desktop is running on your machine. You can start it from the Windows Start menu.

## Step 2: Start Minikube Cluster

Run the following command to start your local Kubernetes cluster:

```bash
minikube start --driver=docker
```

## Step 3: Verify Cluster Status

Once Minikube starts successfully, verify the cluster status:

```bash
kubectl cluster-info
kubectl get nodes
```

## Step 4: Create Kubernetes Manifests

Create the following Kubernetes manifests for the Todo AI Chatbot:

### 4.1 Namespace

Create a namespace for the application:

```yaml
apiVersion: v1
kind: Namespace
metadata:
  name: todo-app
```

### 4.2 PostgreSQL Deployment and Service

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: postgres-deployment
  namespace: todo-app
  labels:
    app: postgres
spec:
  replicas: 1
  selector:
    matchLabels:
      app: postgres
  template:
    metadata:
      labels:
        app: postgres
    spec:
      containers:
      - name: postgres
        image: postgres:13
        env:
        - name: POSTGRES_DB
          value: "todo_db"
        - name: POSTGRES_USER
          value: "todo_user"
        - name: POSTGRES_PASSWORD
          value: "todo_password"
        ports:
        - containerPort: 5432
---
apiVersion: v1
kind: Service
metadata:
  name: postgres-service
  namespace: todo-app
spec:
  selector:
    app: postgres
  ports:
    - protocol: TCP
      port: 5432
      targetPort: 5432
  type: ClusterIP
```

### 4.3 Secrets Configuration

First, create a Kubernetes secret to store sensitive information:

```yaml
apiVersion: v1
kind: Secret
metadata:
  name: backend-secrets
  namespace: todo-app
type: Opaque
data:
  database-url: cG9zdGdyZXNxbDovL3RvZG9fdXNlcjp0b2RvX3Bhc3N3b3JkQHBvc3RncmVzLXNlcnZpY2U6NTQzMi90b2RvX2Ri
  cohere-api-key: Y29oZXJlLWFwaS1rZXktdmFsdWU=  # Replace with your actual API key
  jwt-secret-key: eW91ci1zdXBlci1zZWNyZXQta2V5LWNoYW5nZS1pbi1wcm9kdWN0aW9u  # Replace with your actual secret
```

### 4.4 Backend Deployment and Service

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: backend-deployment
  namespace: todo-app
  labels:
    app: backend
spec:
  replicas: 1
  selector:
    matchLabels:
      app: backend
  template:
    metadata:
      labels:
        app: backend
    spec:
      containers:
      - name: backend
        image: todo-backend:latest  # This will be built from the backend directory
        ports:
        - containerPort: 8000
        env:
        - name: ENVIRONMENT
          value: "production"
        - name: DATABASE_URL
          valueFrom:
            secretKeyRef:
              name: backend-secrets
              key: database-url
        - name: BETTER_AUTH_SECRET
          valueFrom:
            secretKeyRef:
              name: backend-secrets
              key: jwt-secret-key
        - name: SECRET_KEY
          valueFrom:
            secretKeyRef:
              name: backend-secrets
              key: jwt-secret-key
        - name: COHERE_API_KEY
          valueFrom:
            secretKeyRef:
              name: backend-secrets
              key: cohere-api-key
        - name: ALGORITHM
          value: "HS256"
        - name: ACCESS_TOKEN_EXPIRE_MINUTES
          value: "30"
        - name: NEXT_PUBLIC_API_URL
          value: "http://backend-service:8000"
---
apiVersion: v1
kind: Service
metadata:
  name: backend-service
  namespace: todo-app
spec:
  selector:
    app: backend
  ports:
    - protocol: TCP
      port: 8000
      targetPort: 8000
  type: ClusterIP
```

### 4.4 Frontend Deployment and Service

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: frontend-deployment
  namespace: todo-app
  labels:
    app: frontend
spec:
  replicas: 1
  selector:
    matchLabels:
      app: frontend
  template:
    metadata:
      labels:
        app: frontend
    spec:
      containers:
      - name: frontend
        image: todo-frontend:latest  # This will be built from the frontend directory
        ports:
        - containerPort: 3000
        env:
        - name: NODE_ENV
          value: "production"
        - name: NEXT_PUBLIC_API_URL
          value: "http://backend-service:8000"
---
apiVersion: v1
kind: Service
metadata:
  name: frontend-service
  namespace: todo-app
spec:
  selector:
    app: frontend
  ports:
    - protocol: TCP
      port: 3000
      targetPort: 3000
  type: LoadBalancer  # This will expose the frontend externally
```

## Step 5: Build Docker Images

Before deploying, you need to build the Docker images for both frontend and backend:

```bash
# Build backend image
cd backend
docker build -t todo-backend:latest .
cd ..

# Build frontend image
cd frontend
docker build -t todo-frontend:latest .
cd ..
```

## Step 6: Deploy to Kubernetes

Apply the Kubernetes manifests in the correct order:

```bash
kubectl apply -f namespace.yaml
kubectl apply -f postgres-manifest.yaml
kubectl apply -f secrets.yaml  # Apply secrets before the backend that depends on them
kubectl apply -f backend-manifest.yaml
kubectl apply -f frontend-manifest.yaml
```

## Step 7: Access the Application

Get the external IP address of the frontend service:

```bash
kubectl get svc frontend-service -n todo-app
```

Wait for the EXTERNAL-IP to become available, then access the application at `http://<EXTERNAL-IP>:3000`.

Alternatively, you can use minikube tunnel in a separate terminal to access the LoadBalancer service:

```bash
minikube tunnel
```

## Step 8: Monitor the Deployment

Check the status of your deployments:

```bash
kubectl get pods -n todo-app
kubectl get services -n todo-app
kubectl get deployments -n todo-app
```

View logs for troubleshooting:

```bash
kubectl logs -f deployment/backend-deployment -n todo-app
kubectl logs -f deployment/frontend-deployment -n todo-app
```

## Troubleshooting

1. **ImagePullBackOff**: Make sure you've built the Docker images locally before deploying
2. **CrashLoopBackOff**: Check the logs for the failing pod to identify the issue
3. **Service not accessible**: Ensure the LoadBalancer service has an external IP assigned

## Cleanup

To remove the deployment:

```bash
kubectl delete namespace todo-app
```