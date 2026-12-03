# 🏆 Lab 10 (Capstone Project): DevOps End-to-End Pipeline & Microservices

- **Sinh viên thực hiện:** NGUYỄN VĂN NAM — MSSV: `DTC235180129` (Lớp K22, ICTU)
- **Học phần:** Vận hành và Bảo trì Phần mềm (DevOps) — Giảng viên: Cô Phạm Thương
- **Repository:** [https://github.com/namddc/devops-lab1](https://github.com/namddc/devops-lab1)

---

## Kiến trúc tổng thể

```
  [Browser :18080] ──► frontend-app (React + Nginx)
                             │
                             ▼
  [Gateway :18000] ──► api-gateway (Spring Cloud Gateway + CORS)
                        ├──► user-service    (:18001)
                        └──► catalog-service (:18002)

  [CI/CD & Observability Stack]
   GitHub Actions ──► Jenkins (14 Stages) ──► SonarQube / Nexus / Docker Hub
                                         └──► ELK + Prometheus + Grafana
```

---

## Chạy nhanh trên GitHub Codespaces / Docker

### 1. Khởi chạy cụm Microservices (4 services)
```bash
cd lab10
bash scripts/setup-codespaces.sh
```

### 2. Kiểm tra trạng thái & API
```bash
bash scripts/verify.sh
```

### 3. (Tùy chọn) Khởi chạy Infrastructure & Monitoring Stack
```bash
docker compose -f docker-compose-infra.yml up -d
```

### 4. Dọn dẹp
```bash
bash scripts/cleanup.sh
```
