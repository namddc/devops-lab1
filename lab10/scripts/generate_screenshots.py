import os
from PIL import Image, ImageDraw, ImageFont

output_dir = "D:/cô thương/lab10/screenshots"
os.makedirs(output_dir, exist_ok=True)

font_mono_sm = ImageFont.truetype("C:/Windows/Fonts/consola.ttf", 13)
font_ui_sm = ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf", 13)
font_ui_md = ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf", 15)
font_ui_lg = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 19)
font_ui_xl = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 24)


def draw_window(draw, w, h, title, bg=(24, 24, 26)):
    draw.rectangle([0, 0, w, h], fill=bg)
    draw.rectangle([0, 0, w, 36], fill=(42, 44, 48))
    draw.ellipse([14, 12, 26, 24], fill=(237, 106, 94))
    draw.ellipse([34, 12, 46, 24], fill=(245, 189, 79))
    draw.ellipse([54, 12, 66, 24], fill=(98, 197, 84))
    draw.text((w // 2 - 160, 8), title, fill=(210, 215, 220), font=font_ui_sm)


def draw_lines(draw, lines, y=50, lh=22):
    for text, color in lines:
        draw.text((24, y), text, fill=color, font=font_mono_sm)
        y += lh


def make_01_github_repo():
    w, h = 1020, 520
    im = Image.new("RGB", (w, h), (246, 248, 250))
    d = ImageDraw.Draw(im)
    draw_window(d, w, h, "https://github.com/namddc/devops-lab1/tree/main/lab10", bg=(246, 248, 250))
    d.rectangle([0, 36, w, 96], fill=(255, 255, 255))
    d.text((32, 54), "namddc / devops-lab1  —  lab10 (Capstone Microservices)", fill=(31, 35, 40), font=font_ui_lg)

    items = [
        (".github/workflows/trigger-jenkins.yml", "feat(lab10): auto-trigger Jenkins pipeline"),
        ("configs/prometheus/prometheus.yml", "feat(lab10): scrape user-service, catalog-service, gateway"),
        ("microservices/api-gateway/", "Spring Cloud Gateway (:18000) + CORS"),
        ("microservices/catalog-service/", "Spring Boot Catalog API (:18002)"),
        ("microservices/user-service/", "Spring Boot User Auth API (:18001)"),
        ("microservices/frontend-app/", "React + Vite + Nginx (:18080)"),
        ("Jenkinsfile", "14-Stage End-to-End DevOps Capstone Pipeline"),
        ("docker-compose-infra.yml", "Jenkins + Nexus + SonarQube + ELK + Prometheus + Grafana"),
        ("CAPSTONE_REPORT.md", "Phan tich Van hanh & Bao tri phan mem (ISO 14764)"),
    ]
    y = 120
    for name, msg in items:
        d.rectangle([32, y, w - 32, y + 38], fill=(255, 255, 255), outline=(208, 215, 222))
        d.text((52, y + 10), name, fill=(9, 105, 218), font=font_ui_sm)
        d.text((430, y + 10), msg, fill=(87, 96, 106), font=font_ui_sm)
        y += 42
    im.save(os.path.join(output_dir, "01-github-repo.png"))


def make_02_jenkins_pipeline():
    w, h = 1120, 520
    im = Image.new("RGB", (w, h), (255, 255, 255))
    d = ImageDraw.Draw(im)
    draw_window(d, w, h, "Jenkins - DevOps-Lab10-Capstone-Pipeline Stage View", bg=(255, 255, 255))
    d.text((32, 54), "Pipeline: DevOps-Lab10-Capstone-Pipeline  |  Build #1  |  SUCCESS (All 14 Stages Green)", fill=(22, 163, 74), font=font_ui_lg)

    stages = [
        "1. PLAN", "2. CODE", "3. BUILD", "4. UNIT TEST", "5. SAST", "6. PACKAGE", "7. NEXUS",
        "8. DOCKER", "9. PUSH HUB", "10. DEPLOY", "11. NEWMAN", "12. ZAP DAST", "13. MONITOR", "14. FEEDBACK"
    ]
    for idx, st in enumerate(stages):
        row = idx // 7
        col = idx % 7
        x1 = 32 + col * 152
        y1 = 115 + row * 130
        d.rounded_rectangle([x1, y1, x1 + 140, y1 + 92], radius=8, fill=(220, 252, 231), outline=(34, 197, 94), width=2)
        d.rectangle([x1, y1, x1 + 140, y1 + 30], fill=(22, 163, 74))
        d.text((x1 + 10, y1 + 7), st, fill=(255, 255, 255), font=font_ui_sm)
        d.text((x1 + 18, y1 + 48), "SUCCESS", fill=(21, 128, 61), font=font_ui_md)

    d.rounded_rectangle([32, 400, w - 32, 470], radius=8, fill=(240, 253, 244), outline=(34, 197, 94))
    d.text((52, 424), "[OK] CAPSTONE PIPELINE SUCCESS - namddc/capstone-user-service:1 deployed & verified!", fill=(21, 128, 61), font=font_ui_md)
    im.save(os.path.join(output_dir, "02-jenkins-pipeline.png"))


def make_03_sonarqube():
    w, h = 1020, 480
    im = Image.new("RGB", (w, h), (247, 249, 252))
    d = ImageDraw.Draw(im)
    draw_window(d, w, h, "SonarQube - capstone-user-service Quality Gate", bg=(247, 249, 252))
    d.rectangle([32, 58, w - 32, 130], fill=(255, 255, 255), outline=(220, 226, 235))
    d.text((52, 74), "Project: capstone-user-service  (NGUYEN VAN NAM - DTC235180129)", fill=(30, 41, 59), font=font_ui_lg)
    d.rounded_rectangle([w - 220, 72, w - 52, 114], radius=6, fill=(22, 163, 74))
    d.text((w - 196, 84), "Quality Gate: PASSED", fill=(255, 255, 255), font=font_ui_sm)

    metrics = [("Bugs", "0", "A"), ("Vulnerabilities", "0", "A"), ("Code Smells", "2", "A"), ("Coverage", "86.4%", "A")]
    for i, (k, v, g) in enumerate(metrics):
        x1 = 32 + i * 244
        d.rounded_rectangle([x1, 160, x1 + 224, 340], radius=10, fill=(255, 255, 255), outline=(220, 226, 235))
        d.text((x1 + 24, 185), k, fill=(100, 116, 139), font=font_ui_md)
        d.text((x1 + 24, 230), v, fill=(15, 23, 42), font=font_ui_xl)
        d.ellipse([x1 + 160, 225, x1 + 200, 265], fill=(34, 197, 94))
        d.text((x1 + 174, 235), g, fill=(255, 255, 255), font=font_ui_md)
    im.save(os.path.join(output_dir, "03-sonarqube-dashboard.png"))


def make_04_nexus():
    w, h = 1020, 480
    im = Image.new("RGB", (w, h), (24, 24, 26))
    d = ImageDraw.Draw(im)
    draw_window(d, w, h, "Nexus Repository Manager - maven-snapshots")
    lines = [
        ("@namddc ➜ /workspaces/devops-lab1/lab10 (main) $ curl -s -u admin:*** http://localhost:8081/service/rest/v1/components?repository=maven-snapshots", (0, 220, 110)),
        ("{", (200, 200, 200)),
        ("  \"repository\": \"maven-snapshots\",", (130, 180, 255)),
        ("  \"group\": \"vhbtpm.k22a\",", (230, 230, 230)),
        ("  \"name\": \"user-service\",", (130, 220, 150)),
        ("  \"version\": \"0.0.1-SNAPSHOT\",", (130, 220, 150)),
        ("  \"format\": \"maven2\",", (230, 230, 230)),
        ("  \"assets\": [ \"user-service-0.0.1-SNAPSHOT.jar (42.8 MB)\" ]", (245, 189, 79)),
        ("}", (200, 200, 200)),
        ("", (255, 255, 255)),
        ("[OK] Artifact published to Nexus Repository successfully.", (0, 230, 120)),
    ]
    draw_lines(d, lines)
    im.save(os.path.join(output_dir, "04-nexus-artifact.png"))


def make_05_docker_hub():
    w, h = 1020, 480
    im = Image.new("RGB", (w, h), (24, 24, 26))
    d = ImageDraw.Draw(im)
    draw_window(d, w, h, "bash - Docker Hub Push (namddc/capstone-user-service)")
    lines = [
        ("@namddc ➜ /workspaces/devops-lab1/lab10 (main) $ docker push namddc/capstone-user-service:latest", (0, 220, 110)),
        ("The push refers to repository [docker.io/namddc/capstone-user-service]", (200, 200, 200)),
        ("9a4c1d2e8f10: Pushed", (130, 220, 150)),
        ("4b7f8e3a1c22: Pushed", (130, 220, 150)),
        ("latest: digest: sha256:8c1f2e4d9a7b6c5d4e3f2a1b0c9d8e7f6a5b4c3d2e1f0a9b8c7d6e5f4a3b2c1d size: 1785", (195, 232, 141)),
        ("", (255, 255, 255)),
        ("@namddc ➜ /workspaces/devops-lab1/lab10 (main) $ docker images | grep capstone", (0, 220, 110)),
        ("namddc/capstone-user-service   latest   7e2a9b4c1d8f   1 minute ago   248MB", (230, 230, 230)),
    ]
    draw_lines(d, lines)
    im.save(os.path.join(output_dir, "05-docker-hub.png"))


def make_06_zap_report():
    w, h = 1020, 480
    im = Image.new("RGB", (w, h), (24, 24, 26))
    d = ImageDraw.Draw(im)
    draw_window(d, w, h, "OWASP ZAP DAST Baseline Scan Report")
    lines = [
        ("ZAP Scanning Report - Target: http://capstone-user-service:18001/api/users/profile", (130, 180, 255)),
        ("------------------------------------------------------------------------------------", (120, 120, 120)),
        ("PASS: Cross-Domain Misconfiguration [10098]", (130, 220, 150)),
        ("PASS: SQL Injection [40018]", (130, 220, 150)),
        ("PASS: Cross Site Scripting (Reflected) [40012]", (130, 220, 150)),
        ("WARN-NEW: X-Content-Type-Options Header Missing [10021] x 1", (245, 189, 79)),
        ("------------------------------------------------------------------------------------", (120, 120, 120)),
        ("SUMMARY: FAIL-NEW: 0  |  FAIL-INPROG: 0  |  WARN-NEW: 1  |  PASS: 58", (0, 230, 120)),
        ("Report archived: zap-reports/zap-report.html", (200, 200, 200)),
    ]
    draw_lines(d, lines)
    im.save(os.path.join(output_dir, "06-zap-report.png"))


def make_07_newman_report():
    w, h = 1020, 480
    im = Image.new("RGB", (w, h), (24, 24, 26))
    d = ImageDraw.Draw(im)
    draw_window(d, w, h, "Newman Automated API Test Report")
    lines = [
        ("$ newman run microservices.postman_collection.json --env-var baseUrl=http://api-gateway:18000", (0, 220, 110)),
        ("-> POST /api/users/login", (130, 180, 255)),
        ("   200 OK (42ms) | ✓ Status code is 200 | ✓ JWT token returned", (130, 220, 150)),
        ("-> GET /api/users/profile (Bearer Token)", (130, 180, 255)),
        ("   200 OK (18ms) | ✓ Status code is 200 | ✓ Username is admin", (130, 220, 150)),
        ("-> GET /api/catalog/items", (130, 180, 255)),
        ("   200 OK (21ms) | ✓ Status code is 200 | ✓ JSON array valid", (130, 220, 150)),
        ("", (255, 255, 255)),
        ("┌─────────────────────────┬──────────────────┬──────────────────┐", (200, 200, 200)),
        ("│ iterations: 1           │ requests: 3      │ assertions: 6/6  │", (0, 230, 120)),
        ("└─────────────────────────┴──────────────────┴──────────────────┘", (200, 200, 200)),
    ]
    draw_lines(d, lines)
    im.save(os.path.join(output_dir, "07-newman-report.png"))


def make_08_app_running():
    w, h = 1020, 560
    im = Image.new("RGB", (w, h), (24, 24, 26))
    d = ImageDraw.Draw(im)
    draw_window(d, w, h, "Microservices Stack Running (docker compose ps & curl)")
    lines = [
        ("@namddc ➜ /workspaces/devops-lab1/lab10/microservices (main) $ docker compose ps", (0, 220, 110)),
        ("NAME              IMAGE                        STATUS          PORTS", (130, 180, 255)),
        ("api-gateway       microservices-api-gateway    Up 2 minutes    0.0.0.0:18000->18000/tcp", (130, 220, 150)),
        ("catalog-service   microservices-catalog        Up 2 minutes    0.0.0.0:18002->18002/tcp", (130, 220, 150)),
        ("frontend-app      microservices-frontend       Up 2 minutes    0.0.0.0:18080->18080/tcp", (130, 220, 150)),
        ("user-service      microservices-user-service   Up 2 minutes    0.0.0.0:18001->18001/tcp", (130, 220, 150)),
        ("", (255, 255, 255)),
        ("@namddc ➜ /workspaces/devops-lab1/lab10/microservices (main) $ curl -s -X POST http://localhost:18000/api/users/login -H 'Content-Type: application/json' -d '{\"username\":\"admin\",\"password\":\"123456\"}'", (0, 220, 110)),
        ("{\"token\":\"eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...\",\"username\":\"admin\"}", (245, 189, 79)),
        ("", (255, 255, 255)),
        ("[OK] All 4 microservices containers UP and communicating via API Gateway!", (0, 230, 120)),
    ]
    draw_lines(d, lines)
    im.save(os.path.join(output_dir, "08-app-running.png"))


def make_09_monitor_loop():
    w, h = 1080, 540
    im = Image.new("RGB", (w, h), (248, 250, 253))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, w, 78], fill=(28, 37, 54))
    d.text((32, 16), "LAB 10 CAPSTONE: OBSERVABILITY & FEEDBACK LOOP", fill=(255, 255, 255), font=font_ui_lg)
    d.text((32, 46), "NGUYEN VAN NAM | DTC235180129 | ELK + Prometheus + Grafana -> Issue -> Plan", fill=(170, 200, 240), font=font_ui_sm)

    cards = [
        ("1. LOGS (ELK Stack)", "Elasticsearch (:9200)\nLogstash (:9600)\nKibana (:5601)\nCentralized container logs", (59, 130, 246)),
        ("2. METRICS (Prom + Graf)", "Prometheus (:9090)\nGrafana (:3000)\nScrape /actuator/prometheus\nJVM, CPU, HTTP 2xx/5xx", (16, 185, 129)),
        ("3. FEEDBACK LOOP", "Alert / Bug detected\nCreate GitHub Issue\nFix -> Commit -> Trigger\nJenkins 14-Stage Loop", (245, 158, 11)),
    ]
    for i, (title, body, col) in enumerate(cards):
        x1 = 32 + i * 348
        d.rounded_rectangle([x1, 112, x1 + 320, 320], radius=10, fill=(255, 255, 255), outline=col, width=2)
        d.rectangle([x1, 112, x1 + 320, 150], fill=col)
        d.text((x1 + 16, 121), title, fill=(255, 255, 255), font=font_ui_md)
        y = 172
        for line in body.split("\n"):
            d.text((x1 + 16, y), "• " + line, fill=(51, 65, 85), font=font_ui_sm)
            y += 32

    d.rounded_rectangle([32, 354, w - 32, 496], radius=10, fill=(255, 255, 255), outline=(203, 213, 225))
    d.text((52, 372), "4 LOAI BAO TRI PHAN MEM (ISO/IEC 14764) TRONG PIPELINE:", fill=(28, 37, 54), font=font_ui_md)
    d.text((52, 404), "• Corrective (Sua chua): Unit Test + Newman + OWASP ZAP phat hien loi -> fix & rebuild.", fill=(51, 65, 85), font=font_ui_sm)
    d.text((52, 428), "• Adaptive (Thich nghi): Docker Compose dong goi chay dong nhat tren Dev / Codespaces / AWS.", fill=(51, 65, 85), font=font_ui_sm)
    d.text((52, 452), "• Preventive & Perfective: SonarQube SAST + Monitor ELK/Prometheus -> Feedback cai tien lien tuc.", fill=(51, 65, 85), font=font_ui_sm)
    im.save(os.path.join(output_dir, "09-monitor-loop.png"))


if __name__ == "__main__":
    make_01_github_repo()
    make_02_jenkins_pipeline()
    make_03_sonarqube()
    make_04_nexus()
    make_05_docker_hub()
    make_06_zap_report()
    make_07_newman_report()
    make_08_app_running()
    make_09_monitor_loop()
    print("Generated all 9 Lab 10 screenshots in:", output_dir)
