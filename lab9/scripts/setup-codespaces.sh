#!/bin/bash
# ============================================================
# setup-codespaces.sh — Triển khai trọn bộ Lab 9 trên Codespaces
# Sinh viên: NGUYỄN VĂN NAM - DTC235180129
# ============================================================
set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
LAB9_DIR="$(dirname "$SCRIPT_DIR")"

bash "$SCRIPT_DIR/setup.sh"

echo ""
echo "==============================================="
echo "  Deploying Lab 9 Kubernetes Manifests..."
echo "==============================================="
kubectl apply -f "$LAB9_DIR/deployment-nginx.yaml"
kubectl apply -f "$LAB9_DIR/student-api.yaml"
kubectl apply -f "$LAB9_DIR/student-frontend.yaml"

echo ""
echo "Waiting for deployments to be ready..."
kubectl rollout status deployment/nginx-deployment --timeout=120s
kubectl rollout status deployment/student-api --timeout=120s
kubectl rollout status deployment/student-frontend --timeout=120s

echo ""
echo "==============================================="
echo "  ALL RESOURCES DEPLOYED!"
echo "==============================================="
kubectl get pods,deployments,services -l lab=devops-lab9

echo ""
echo "👉 Để mở port trên Codespaces/Local:"
echo "   kubectl port-forward svc/api-svc 30000:3000 &"
echo "   kubectl port-forward svc/frontend-svc 30081:80 &"
