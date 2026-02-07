# Script to analyze cluster health - check node readiness and detect memory/CPU pressure

echo "Analyzing cluster health..."

# Check if kubectl is available
if ! command -v kubectl &> /dev/null; then
    echo "kubectl is not installed or not in PATH. Please install kubectl before proceeding."
    exit 1
fi

echo "Checking node status..."
kubectl get nodes

echo ""
echo "Checking node resource usage..."
kubectl top nodes

echo ""
echo "Checking for nodes with memory pressure..."
kubectl get nodes -o json | jq '.items[] | select(.status.conditions[]?.type == "MemoryPressure" and .status.conditions[]?.status == "True") | .metadata.name'

echo ""
echo "Checking for nodes with disk pressure..."
kubectl get nodes -o json | jq '.items[] | select(.status.conditions[]?.type == "DiskPressure" and .status.conditions[]?.status == "True") | .metadata.name'

echo ""
echo "Checking for nodes with PID pressure..."
kubectl get nodes -o json | jq '.items[] | select(.status.conditions[]?.type == "PIDPressure" and .status.conditions[]?.status == "True") | .metadata.name'

echo ""
echo "Checking for nodes not ready..."
kubectl get nodes -o json | jq '.items[] | select(.status.conditions[]?.type == "Ready" and .status.conditions[]?.status != "True") | .metadata.name'

echo ""
echo "Cluster health analysis completed."