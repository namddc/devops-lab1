#!/bin/bash
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
LAB10_DIR="$(dirname "$SCRIPT_DIR")"

echo "Stopping Microservices..."
cd "$LAB10_DIR/microservices" && docker compose down || true
echo "Stopping Infra stack (if running)..."
cd "$LAB10_DIR" && docker compose -f docker-compose-infra.yml down || true
echo "Cleanup complete!"
