#!/bin/bash
# ============================================================
# verify.sh — Kiểm tra hệ thống Microservices & Capstone Lab 10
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
echo "  VERIFY — Lab 10 Capstone Microservices"
echo "==============================================="

for svc in user-service catalog-service api-gateway frontend-app; do
    if docker ps --format '{{.Names}}' | grep -q "^${svc}$"; then
        check "Container $svc running" "OK"
    else
        check "Container $svc running" "Not running"
    fi
done

curl -sf -X POST http://localhost:18000/api/users/login \
  -H "Content-Type: application/json" \
  -d '{"username":"admin","password":"123456"}' >/dev/null \
  && check "API Gateway -> user-service login" "OK" \
  || check "API Gateway -> user-service login" "Failed"

curl -sf http://localhost:18080 >/dev/null \
  && check "Frontend App (:18080) reachable" "OK" \
  || check "Frontend App (:18080) reachable" "Failed"

echo ""
echo "==============================================="
echo "  RESULTS: $PASS/$TOTAL PASS, $FAIL FAIL"
echo "==============================================="
