# Lab 9: Kubernetes & Triển khai Microservices — Ôn tập Tổng hợp

- **Sinh viên thực hiện:** NGUYỄN VĂN NAM — MSSV: `DTC235180129` (Lớp K22, ICTU)
- **Học phần:** Vận hành và Bảo trì Phần mềm (DevOps) — Giảng viên: Cô Phạm Thương
- **Repository:** [https://github.com/namddc/devops-lab1](https://github.com/namddc/devops-lab1)

---

## Kiến trúc Microservices trên Kubernetes

```
   Browser (Client)
       │
       ├───► frontend-svc (NodePort :30081) ──► student-frontend (2 Pods, nginx:alpine)
       │                                              │
       └───► api-svc      (NodePort :30000) ◄─────────┘ (fetch /api/students)
                   │
                   ▼
             student-api (2 Pods, node:18-alpine :3000)
```

---

## Cấu trúc thư mục `lab9/`

```text
lab9/
├── deployment-nginx.yaml          # Deployment 3 replicas + Service NodePort :30080
├── student-api.yaml               # Microservice Backend (Node.js :3000, NodePort :30000)
├── student-frontend.yaml          # Microservice Frontend (Nginx :80, NodePort :30081)
├── ho_ten_mssv.txt                # Báo cáo chi tiết 7 checkpoint, bảng tổng kết & 5 câu hỏi
├── README.md                      # Tài liệu hướng dẫn & tổng kết Lab 9
├── screenshots/                   # 7 ảnh minh chứng thực hành
│   ├── 01-minikube-ready.png
│   ├── 02-deployment-pods.png
│   ├── 03-self-healing.png
│   ├── 04-microservices-all.png
│   ├── 05-frontend-browser.png
│   ├── 06-scale-update.png
│   └── 07-devops-pipeline.png
└── scripts/
    ├── setup.sh                   # Cài đặt Minikube + kubectl & khởi động cluster
    ├── setup-codespaces.sh        # Triển khai trọn bộ Lab 9 trên GitHub Codespaces
    ├── verify.sh                  # Kiểm tra tự động các resource K8s
    ├── cleanup.sh                 # Dọn dẹp toàn bộ resources Lab 9
    ├── generate_screenshots.py    # Script tạo bộ ảnh minh chứng chuẩn
    └── create_submission_zip.py   # Script đóng gói file nộp LMS
```

---

## Hướng dẫn chạy nhanh (Quick Start)

### 1. Khởi động Minikube & Deploy tất cả manifests
```bash
cd lab9
bash scripts/setup-codespaces.sh
```

### 2. Kiểm tra trạng thái toàn bộ tài nguyên
```bash
bash scripts/verify.sh
kubectl get pods,deployments,services -l lab=devops-lab9
```

### 3. Truy cập ứng dụng từ trình duyệt
Nếu chạy với Minikube trên máy cá nhân hoặc Codespaces:
```bash
# Cách 1: Dùng Minikube service
minikube service api-svc --url
minikube service frontend-svc

# Cách 2: Dùng port-forward (rất tiện trên GitHub Codespaces)
kubectl port-forward svc/api-svc 30000:3000 &
kubectl port-forward svc/frontend-svc 30081:80 &
```
Sau đó mở `http://localhost:30081` để xem giao diện **Student Manager**.

### 4. Thử nghiệm Scale, Rolling Update & Rollback
```bash
# Scale API lên 5 pods rồi thu về 2
kubectl scale deployment student-api --replicas=5
kubectl get pods -l app=student-api
kubectl scale deployment student-api --replicas=2

# Rolling Update lên node:20-alpine
kubectl set image deployment/student-api api=node:20-alpine
kubectl rollout status deployment/student-api

# Rollback về phiên bản trước
kubectl rollout undo deployment/student-api
```

### 5. Dọn dẹp sau khi thực hành
```bash
bash scripts/cleanup.sh
minikube stop
```

---

## Bảng Tổng kết 9 Bài học DevOps

| Bài | Chủ đề | Công cụ chính | Trạng thái | Kỹ năng đạt được |
|:---:|--------|-------------|:---:|------------------|
| 1 | Tổng quan DevOps | GitHub Actions, Pages | ✅ | CI/CD pipeline đầu tiên |
| 2 | Nguyên tắc CALMS | VS Code, Git, Docker | ✅ | Automation + Lean |
| 3 | IaC | Terraform, AWS | ✅ | Provision infrastructure bằng code |
| 4 | Config Management | Ansible | ✅ | Quản lý cấu hình server |
| 5 | Version Control | Git, GitHub | ✅ | Git Flow + Code Review |
| 6 | Testing | Postman, ZAP, SonarQube | ✅ | SAST + DAST + Functional |
| 7 | CI | Jenkins, Nexus, Maven | ✅ | CI Pipeline tự động |
| 8 | CD | Docker, Jenkins | ✅ | Container hóa + CD |
| 9 | Container Orchestration | Kubernetes, Minikube | ✅ | K8s + Microservices |
