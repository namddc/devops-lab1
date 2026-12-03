#!/bin/bash
# ============================================================
# cleanup.sh — Xóa toàn bộ resources Lab 9 trên Kubernetes
# ============================================================
echo "Cleaning up Lab 9 Kubernetes resources..."
kubectl delete -l lab=devops-lab9 deployments,services --ignore-not-found=true
echo "Done! (Để tắt Minikube hoàn toàn, chạy: minikube stop)"
