#!/bin/bash
# Script to build container images for the Todo AI Chatbot

set -e  # Exit on any error

echo "Building container images for Todo AI Chatbot..."

# Build backend image
echo "Building backend image..."
cd ../backend
docker build -t todo-backend:latest .
if [ $? -eq 0 ]; then
    echo "✓ Backend image built successfully"
else
    echo "✗ Failed to build backend image"
    exit 1
fi
cd ..

# Build frontend image
echo "Building frontend image..."
cd frontend
docker build -t todo-frontend:latest .
if [ $? -eq 0 ]; then
    echo "✓ Frontend image built successfully"
else
    echo "✗ Failed to build frontend image"
    exit 1
fi
cd ..

echo ""
echo "Container images built successfully!"
echo "Images created:"
echo "- todo-backend:latest"
echo "- todo-frontend:latest"
echo ""
echo "These images are tagged appropriately for use with the Kubernetes deployment."