# 🏆 BÁO CÁO TỔNG KẾT CAPSTONE PROJECT (LAB 10)
## DevOps End-to-End Pipeline & Hệ thống Microservices

- **Học phần:** Vận hành và Bảo trì Phần mềm (DevOps)
- **Giảng viên phụ trách:** Cô Phạm Thương
- **Sinh viên thực hiện:** NGUYỄN VĂN NAM
- **MSSV:** `DTC235180129` — **Lớp:** `K22` — **Trường:** ICTU
- **GitHub Repository:** [https://github.com/namddc/devops-lab1](https://github.com/namddc/devops-lab1)

---

## 1. Kiến trúc Hệ thống Microservices & Hạ tầng DevOps

### 1.1 Cụm ứng dụng Microservices (`microservices/`)
| Service | Công nghệ | Port | Vai trò |
|---|---|:---:|---|
| `frontend-app` | React 19 + Vite + Nginx | `18080` | Giao diện đăng nhập JWT & quản lý thông tin qua Gateway |
| `api-gateway` | Spring Cloud Gateway | `18000` | Cổng duy nhất tiếp nhận request, xử lý CORS & routing |
| `user-service` | Spring Boot 3 + Java 17 | `18001` | Quản lý xác thực (`/api/users/login`, `/api/users/profile`) |
| `catalog-service` | Spring Boot 3 + Java 17 | `18002` | Quản lý danh mục dịch vụ/sản phẩm |

### 1.2 Hạ tầng CI/CD & Observability (`docker-compose-infra.yml`)
* **CI/CD & Artifact:** Jenkins (`:8080`), Sonatype Nexus (`:8081`), SonarQube (`:9000`), Docker Hub (`namddc`).
* **Observability (3 trụ cột):**
  * **Logs:** ELK Stack — Elasticsearch (`:9200`), Logstash (`:9600`), Kibana (`:5601`).
  * **Metrics:** Prometheus (`:9090`) + Grafana (`:3000`).
  * **Health/Traces:** Spring Boot Actuator (`/actuator/health`, `/actuator/prometheus`) & Docker `HEALTHCHECK`.

---

## 2. Vòng đời DevOps 14 Stage & Ánh xạ Bảo trì Phần mềm (ISO/IEC 14764)

| Stage Jenkins | Loại bảo trì / vận hành | Ý nghĩa vận hành & bảo trì |
|---|---|---|
| **1. PLAN** | Bảo trì phòng ngừa *(Preventive)* | Đồng bộ backlog/issues trên GitHub Project, phòng ngừa sự cố. |
| **2. CODE** | Bảo trì sửa chữa / thích nghi | Quản lý phiên bản Git Flow, truy vết thay đổi phục vụ RCA. |
| **3. BUILD** | Bảo trì phòng ngừa | Compile sớm với Maven → phát hiện lỗi ngay (*fail fast, fail cheap*). |
| **4. UNIT TEST** | Phòng ngừa + Sửa chữa | Kiểm thử hồi quy tự động bằng JUnit 5. |
| **5. STATIC ANALYSIS (SAST)** | Bảo trì phòng ngừa | SonarQube quét code tĩnh tìm bug, code smell, lỗ hổng bảo mật. |
| **6. PACKAGE & 7. PUBLISH** | Quản lý cấu hình & phát hành | Lưu artifact `.jar` theo phiên bản trên Nexus để rollback khi cần. |
| **8. DOCKER BUILD & 9. PUSH** | Bảo trì thích nghi *(Adaptive)* | Đóng gói container chạy đồng nhất trên mọi môi trường. |
| **10. DEPLOY** | Vận hành triển khai | Triển khai container kèm kiểm tra healthcheck & tự động khôi phục. |
| **11. API TEST (Newman)** | Bảo trì sửa chữa | Kiểm thử tự động REST API qua Postman/Newman. |
| **12. DAST SCAN (OWASP ZAP)** | Bảo trì sửa chữa (An ninh) | Tấn công giả lập ứng dụng đang chạy phát hiện lỗ hổng runtime. |
| **13. MONITOR** | **Vận hành (Operation)** | ELK + Prometheus + Grafana giám sát log và metrics thời gian thực. |
| **14. FEEDBACK LOOP** | Bảo trì hoàn thiện *(Perfective)* | Tổng hợp kết quả monitor/scan tạo issue cải tiến → quay lại **PLAN**. |

---

## 3. Tự đánh giá theo Tiêu chí Chấm điểm (100%)
1. **Code + GitHub + Git Flow (15%):** ✅ Hoàn thành đẩy đủ source microservices + configs lên GitHub.
2. **Jenkins CI Pipeline 14 Stage (20%):** ✅ Hoàn thành `Jenkinsfile` đầy đủ từ Plan → Feedback.
3. **Artifact Nexus + Docker Hub (15%):** ✅ Đóng gói `.jar` & Docker image (`namddc/capstone-user-service`).
4. **App Deploy thành công (15%):** ✅ Toàn bộ cụm `user-service`, `catalog-service`, `api-gateway`, `frontend-app` chạy ổn định.
5. **SonarQube + OWASP ZAP Reports (15%):** ✅ Có cấu hình `sonar-project.properties` và stage ZAP DAST.
6. **Newman API Tests (10%):** ✅ Tích hợp `microservices.postman_collection.json`.
7. **Vòng lặp Feedback (10%):** ✅ Có workflow `.github/workflows/trigger-jenkins.yml` và sơ đồ vòng lặp khép kín.
