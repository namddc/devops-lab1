#!/bin/bash
# ============================================================
# setup.sh — Script cài đặt & khởi chạy Minikube + kubectl
# Sinh viên: NGUYỄN VĂN NAM - DTC235180129
# ============================================================
set -e
echo "==============================================="
echo "  Lab 9 — Setup Kubernetes Environment"
echo "==============================================="
echo ""

echo "[1/4] Checking Docker..."
if ! docker info &>/dev/null; then
    echo "ERROR: Docker not running! Start Docker Desktop or Codespaces Docker."
    exit 1
fi
echo "Docker: $(docker --version)"

echo "[2/4] Checking kubectl..."
if ! command -v kubectl &>/dev/null; then
    echo "Installing kubectl..."
    curl -LO "https://dl.k8s.io/release/$(curl -L -s https://dl.k8s.io/release/stable.txt)/bin/linux/amd64/kubectl"
    sudo install -o root -g root -m 0755 kubectl /usr/local/bin/kubectl
    rm -f kubectl
fi
echo "kubectl: $(kubectl version --client --short 2>/dev/null || kubectl version --client)"

echo "[3/4] Checking Minikube..."
if ! command -v minikube &>/dev/null; then
    echo "Installing Minikube..."
    curl -LO https://storage.googleapis.com/minikube/releases/latest/minikube-linux-amd64
    sudo install minikube-linux-amd64 /usr/local/bin/minikube
    rm -f minikube-linux-amd64
fi

echo "[4/4] Starting Minikube cluster..."
minikube start --driver=docker --memory=3072 --cpus=2

echo ""
echo "==============================================="
echo "  SETUP COMPLETE!"
echo "==============================================="
kubectl cluster-info
kubectl get nodes
