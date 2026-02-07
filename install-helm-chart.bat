# Script to install the Helm chart for Todo AI Chatbot

echo "Installing Todo AI Chatbot Helm chart..."

# Check if Helm is available
if ! command -v helm &> /dev/null; then
    echo "Helm is not installed. Please install Helm before proceeding."
    exit 1
fi

# Check if kubectl is available
if ! command -v kubectl &> /dev/null; then
    echo "kubectl is not installed. Please install kubectl before proceeding."
    exit 1
fi

# Navigate to the Helm chart directory
cd k8s/helm/todo-app

# Install the Helm chart
helm upgrade --install todo-app . --namespace todo-app --create-namespace --timeout=10m

if [ $? -eq 0 ]; then
    echo "Helm chart installed successfully!"
    echo "To check the status of your release, run: helm status todo-app -n todo-app"
    echo "To see the deployed resources, run: kubectl get all -n todo-app"
else
    echo "Failed to install Helm chart. Please check the error messages above."
    exit 1
fi