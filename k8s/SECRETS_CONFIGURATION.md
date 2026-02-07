# Kubernetes Secrets Configuration Guide

This guide explains how to properly configure secrets for the Todo AI Chatbot application in Kubernetes.

## Required Environment Variables

The application requires the following sensitive environment variables to be configured as Kubernetes secrets:

1. **DATABASE_URL**: Connection string for the PostgreSQL database
2. **COHERE_API_KEY**: API key for Cohere AI services
3. **JWT Secret Key**: Secret key for JWT token signing and verification

## Production Setup

### Option 1: Update values.yaml (Recommended for development/testing)

Update the `k8s/helm/todo-app/values.yaml` file with your actual secret values:

```yaml
backend:
  secrets:
    enabled: true
    databaseUrl: "postgresql://username:password@host:port/database"
    jwtSecretKey: "your-actual-jwt-secret-key-here"
    cohereApiKey: "your-actual-cohere-api-key-here"
```

### Option 2: Override values during Helm installation

```bash
helm upgrade --install todo-app . \
  --namespace todo-app \
  --create-namespace \
  --set backend.secrets.databaseUrl="postgresql://username:password@host:port/database" \
  --set backend.secrets.jwtSecretKey="your-actual-jwt-secret-key-here" \
  --set backend.secrets.cohereApiKey="your-actual-cohere-api-key-here"
```

### Option 3: External Secret Management (Production Recommended)

For production environments, consider using external secret management solutions like:

- HashiCorp Vault
- AWS Secrets Manager
- Azure Key Vault
- Google Cloud Secret Manager

With tools like External Secrets Operator to securely inject secrets into your Kubernetes cluster.

## Security Best Practices

1. **Never commit secrets to version control**
2. **Use strong, randomly generated keys**
3. **Rotate secrets regularly**
4. **Use different secrets for different environments**
5. **Restrict access to secrets using RBAC**

## Base64 Encoding Note

In the Kubernetes Secret manifest, values are stored as base64-encoded strings. To encode your values:

```bash
echo -n 'your-secret-value' | base64
```

To decode for verification:

```bash
echo 'base64-encoded-value' | base64 --decode
```

Note: The `-n` flag in the echo command prevents adding a newline character, which is important for secrets.

## Verification

After deployment, verify that the secrets are properly configured:

```bash
# Check if the secret exists
kubectl get secrets -n todo-app

# Describe the secret (be careful with this in production as it shows details)
kubectl describe secret backend-secrets -n todo-app

# Check if pods are running without errors
kubectl get pods -n todo-app
kubectl logs -l app=backend -n todo-app
```