#!/bin/bash
# ============================================================
# setup-codespaces.sh — Build & chạy cụm Microservices Lab 10
# Sinh viên: NGUYỄN VĂN NAM - DTC235180129
# ============================================================
set -e
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
LAB10_DIR="$(dirname "$SCRIPT_DIR")"

echo "==============================================="
echo "  Lab 10 (Capstone) — Start Microservices Stack"
echo "==============================================="

cd "$LAB10_DIR/microservices"
docker compose up --build -d

echo ""
echo "Waiting for services to boot (15s)..."
sleep 15
docker compose ps

echo ""
echo "👉 Ports:"
echo "   - Frontend App   : http://localhost:18080"
echo "   - API Gateway    : http://localhost:18000"
echo "   - User Service   : http://localhost:18001"
echo "   - Catalog Service: http://localhost:18002"
