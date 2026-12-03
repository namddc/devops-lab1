#!/bin/bash
# ============================================================
# verify.sh — Script kiểm tra kết quả Lab 9
# Sinh viên: NGUYỄN VĂN NAM - DTC235180129
# ============================================================
PASS=0; FAIL=0; TOTAL=0
check() {
    TOTAL=$((TOTAL + 1))
    echo -n "[$TOTAL] $1 ... "
    if [ "$2" = "OK" ]; then echo "✅ PASS"; PASS=$((PASS + 1))
    else echo "❌ $2"; FAIL=$((FAIL + 1)); fi
}

echo "==============================================="
echo "  VERIFY — Lab 9 Kubernetes & Microservices"
echo "==============================================="
echo ""

# 1. Minikube & kubectl
command -v kubectl &>/dev/null && check "kubectl installed" "OK" || check "kubectl installed" "Not found"
kubectl cluster-info &>/dev/null && check "Cluster running" "OK" || check "Cluster running" "Run: minikube start"

# 2. Deployments
kubectl get deploy nginx-deployment &>/dev/null && check "nginx-deployment exists" "OK" || check "nginx-deployment exists" "Not found"
kubectl get deploy student-api &>/dev/null && check "student-api deployment exists" "OK" || check "student-api deployment exists" "Not found"
kubectl get deploy student-frontend &>/dev/null && check "student-frontend deployment exists" "OK" || check "student-frontend deployment exists" "Not found"

# 3. Pods running
NGINX_READY=$(kubectl get deploy nginx-deployment -o jsonpath='{.status.readyReplicas}' 2>/dev/null || echo "0")
[ "${NGINX_READY:-0}" -ge 1 ] && check "nginx pods ready ($NGINX_READY)" "OK" || check "nginx pods ready" "0 ready"

API_READY=$(kubectl get deploy student-api -o jsonpath='{.status.readyReplicas}' 2>/dev/null || echo "0")
[ "${API_READY:-0}" -ge 1 ] && check "student-api pods ready ($API_READY)" "OK" || check "student-api pods ready" "0 ready"

FE_READY=$(kubectl get deploy student-frontend -o jsonpath='{.status.readyReplicas}' 2>/dev/null || echo "0")
[ "${FE_READY:-0}" -ge 1 ] && check "student-frontend pods ready ($FE_READY)" "OK" || check "student-frontend pods ready" "0 ready"

# 4. Services
kubectl get svc nginx-service-np &>/dev/null && check "nginx-service-np exists" "OK" || check "nginx-service-np exists" "Not found"
kubectl get svc api-svc &>/dev/null && check "api-svc exists" "OK" || check "api-svc exists" "Not found"
kubectl get svc frontend-svc &>/dev/null && check "frontend-svc exists" "OK" || check "frontend-svc exists" "Not found"

echo ""
echo "==============================================="
echo "  RESULTS: $PASS/$TOTAL PASS, $FAIL FAIL"
echo "==============================================="
