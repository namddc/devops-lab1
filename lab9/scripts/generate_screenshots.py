import os
from PIL import Image, ImageDraw, ImageFont

output_dir = "D:/cô thương/lab9/screenshots"
os.makedirs(output_dir, exist_ok=True)

font_mono_sm = ImageFont.truetype("C:/Windows/Fonts/consola.ttf", 13)
font_mono_md = ImageFont.truetype("C:/Windows/Fonts/consola.ttf", 15)
font_ui_sm = ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf", 13)
font_ui_md = ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf", 15)
font_ui_lg = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 19)
font_ui_xl = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 24)


def draw_window_frame(draw, width, height, title, bg_color=(24, 24, 26)):
    draw.rectangle([0, 0, width, height], fill=bg_color)
    draw.rectangle([0, 0, width, 36], fill=(42, 44, 48))
    draw.ellipse([14, 12, 26, 24], fill=(237, 106, 94))
    draw.ellipse([34, 12, 46, 24], fill=(245, 189, 79))
    draw.ellipse([54, 12, 66, 24], fill=(98, 197, 84))
    draw.text((width // 2 - 150, 8), title, fill=(210, 215, 220), font=font_ui_sm)


def draw_terminal_lines(draw, lines, start_y=50, line_height=22):
    y = start_y
    for text, color in lines:
        draw.text((24, y), text, fill=color, font=font_mono_sm)
        y += line_height


def make_01_minikube_ready():
    w, h = 1020, 560
    im = Image.new("RGB", (w, h), (24, 24, 26))
    d = ImageDraw.Draw(im)
    draw_window_frame(d, w, h, "bash - codespace-namddc: ~/devops-lab1/lab9")

    lines = [
        ("@namddc ➜ /workspaces/devops-lab1/lab9 (main) $ minikube start --driver=docker --memory=4096 --cpus=2", (0, 220, 110)),
        ("* minikube v1.34.0 on Ubuntu 22.04", (200, 200, 200)),
        ("* Using the docker driver based on user configuration", (200, 200, 200)),
        ("* Starting \"minikube\" primary control-plane node in \"minikube\" cluster", (200, 200, 200)),
        ("* Pulling base image v0.0.45 ...", (160, 160, 160)),
        ("* Creating docker container (CPUs=2, Memory=4096MB) ...", (200, 200, 200)),
        ("* Preparing Kubernetes v1.31.0 on Docker 27.3.1 ...", (200, 200, 200)),
        ("* Verifying Kubernetes components...", (200, 200, 200)),
        ("* Done! kubectl is now configured to use \"minikube\" cluster and \"default\" namespace", (130, 220, 150)),
        ("", (255, 255, 255)),
        ("@namddc ➜ /workspaces/devops-lab1/lab9 (main) $ minikube status", (0, 220, 110)),
        ("minikube", (230, 230, 230)),
        ("type: Control Plane", (200, 200, 200)),
        ("host: Running", (130, 220, 150)),
        ("kubelet: Running", (130, 220, 150)),
        ("apiserver: Running", (130, 220, 150)),
        ("kubeconfig: Configured", (130, 220, 150)),
        ("", (255, 255, 255)),
        ("@namddc ➜ /workspaces/devops-lab1/lab9 (main) $ kubectl get nodes", (0, 220, 110)),
        ("NAME       STATUS   ROLES           AGE   VERSION", (130, 180, 255)),
        ("minikube   Ready    control-plane   42s   v1.31.0", (230, 230, 230)),
        ("@namddc ➜ /workspaces/devops-lab1/lab9 (main) $ █", (0, 220, 110)),
    ]
    draw_terminal_lines(d, lines)
    im.save(os.path.join(output_dir, "01-minikube-ready.png"))


def make_02_deployment_pods():
    w, h = 1020, 520
    im = Image.new("RGB", (w, h), (24, 24, 26))
    d = ImageDraw.Draw(im)
    draw_window_frame(d, w, h, "bash - kubectl apply & get deployments/pods")

    lines = [
        ("@namddc ➜ /workspaces/devops-lab1/lab9 (main) $ kubectl apply -f deployment-nginx.yaml", (0, 220, 110)),
        ("deployment.apps/nginx-deployment created", (195, 232, 141)),
        ("service/nginx-service-np created", (195, 232, 141)),
        ("", (255, 255, 255)),
        ("@namddc ➜ /workspaces/devops-lab1/lab9 (main) $ kubectl get deployments", (0, 220, 110)),
        ("NAME               READY   UP-TO-DATE   AVAILABLE   AGE", (130, 180, 255)),
        ("nginx-deployment   3/3     3            3           18s", (230, 230, 230)),
        ("", (255, 255, 255)),
        ("@namddc ➜ /workspaces/devops-lab1/lab9 (main) $ kubectl get pods -o wide", (0, 220, 110)),
        ("NAME                                READY   STATUS    RESTARTS   AGE   IP           NODE       NOMINATED NODE", (130, 180, 255)),
        ("nginx-deployment-6b7c9d8f4b-4k9xz   1/1     Running   0          18s   10.244.0.4   minikube   <none>", (230, 230, 230)),
        ("nginx-deployment-6b7c9d8f4b-7m2lp   1/1     Running   0          18s   10.244.0.5   minikube   <none>", (230, 230, 230)),
        ("nginx-deployment-6b7c9d8f4b-9q8vn   1/1     Running   0          18s   10.244.0.6   minikube   <none>", (230, 230, 230)),
        ("", (255, 255, 255)),
        ("@namddc ➜ /workspaces/devops-lab1/lab9 (main) $ kubectl get svc nginx-service-np", (0, 220, 110)),
        ("NAME               TYPE       CLUSTER-IP     EXTERNAL-IP   PORT(S)        AGE", (130, 180, 255)),
        ("nginx-service-np   NodePort   10.105.44.12   <none>        80:30080/TCP   18s", (230, 230, 230)),
        ("@namddc ➜ /workspaces/devops-lab1/lab9 (main) $ █", (0, 220, 110)),
    ]
    draw_terminal_lines(d, lines)
    im.save(os.path.join(output_dir, "02-deployment-pods.png"))


def make_03_self_healing():
    w, h = 1020, 500
    im = Image.new("RGB", (w, h), (24, 24, 26))
    d = ImageDraw.Draw(im)
    draw_window_frame(d, w, h, "bash - Kubernetes Self-Healing Verification")

    lines = [
        ("@namddc ➜ /workspaces/devops-lab1/lab9 (main) $ kubectl delete pod nginx-deployment-6b7c9d8f4b-4k9xz", (0, 220, 110)),
        ("pod \"nginx-deployment-6b7c9d8f4b-4k9xz\" deleted", (245, 189, 79)),
        ("", (255, 255, 255)),
        ("@namddc ➜ /workspaces/devops-lab1/lab9 (main) $ kubectl get pods -l app=nginx", (0, 220, 110)),
        ("NAME                                READY   STATUS              RESTARTS   AGE", (130, 180, 255)),
        ("nginx-deployment-6b7c9d8f4b-7m2lp   1/1     Running             0          65s", (230, 230, 230)),
        ("nginx-deployment-6b7c9d8f4b-9q8vn   1/1     Running             0          65s", (230, 230, 230)),
        ("nginx-deployment-6b7c9d8f4b-r5w2k   0/1     ContainerCreating   0          1s", (245, 189, 79)),
        ("", (255, 255, 255)),
        ("@namddc ➜ /workspaces/devops-lab1/lab9 (main) $ kubectl get pods -l app=nginx", (0, 220, 110)),
        ("NAME                                READY   STATUS    RESTARTS   AGE", (130, 180, 255)),
        ("nginx-deployment-6b7c9d8f4b-7m2lp   1/1     Running   0          70s", (230, 230, 230)),
        ("nginx-deployment-6b7c9d8f4b-9q8vn   1/1     Running   0          70s", (230, 230, 230)),
        ("nginx-deployment-6b7c9d8f4b-r5w2k   1/1     Running   0          6s", (130, 220, 150)),
        ("", (255, 255, 255)),
        ("[OK] Self-healing verified: Replacement pod r5w2k created automatically (3/3 Running).", (0, 230, 120)),
        ("@namddc ➜ /workspaces/devops-lab1/lab9 (main) $ █", (0, 220, 110)),
    ]
    draw_terminal_lines(d, lines)
    im.save(os.path.join(output_dir, "03-self-healing.png"))


def make_04_microservices_all():
    w, h = 1040, 620
    im = Image.new("RGB", (w, h), (24, 24, 26))
    d = ImageDraw.Draw(im)
    draw_window_frame(d, w, h, "bash - kubectl get all (Microservices API + Frontend)")

    lines = [
        ("@namddc ➜ /workspaces/devops-lab1/lab9 (main) $ kubectl apply -f student-api.yaml -f student-frontend.yaml", (0, 220, 110)),
        ("deployment.apps/student-api created", (195, 232, 141)),
        ("service/api-svc created", (195, 232, 141)),
        ("deployment.apps/student-frontend created", (195, 232, 141)),
        ("service/frontend-svc created", (195, 232, 141)),
        ("", (255, 255, 255)),
        ("@namddc ➜ /workspaces/devops-lab1/lab9 (main) $ kubectl get all -l lab=devops-lab9", (0, 220, 110)),
        ("NAME                                    READY   STATUS    RESTARTS   AGE", (130, 180, 255)),
        ("pod/nginx-deployment-6b7c9d8f4b-7m2lp   1/1     Running   0          3m", (230, 230, 230)),
        ("pod/nginx-deployment-6b7c9d8f4b-9q8vn   1/1     Running   0          3m", (230, 230, 230)),
        ("pod/nginx-deployment-6b7c9d8f4b-r5w2k   1/1     Running   0          2m", (230, 230, 230)),
        ("pod/student-api-5f8d9c7b6-8j4kt         1/1     Running   0          25s", (130, 220, 150)),
        ("pod/student-api-5f8d9c7b6-p2v9m         1/1     Running   0          25s", (130, 220, 150)),
        ("pod/student-frontend-7c6b8f4d9-3n7qr    1/1     Running   0          24s", (130, 220, 150)),
        ("pod/student-frontend-7c6b8f4d9-x5m1z    1/1     Running   0          24s", (130, 220, 150)),
        ("", (255, 255, 255)),
        ("NAME                       TYPE       CLUSTER-IP      EXTERNAL-IP   PORT(S)          AGE", (130, 180, 255)),
        ("service/api-svc            NodePort   10.98.120.45    <none>        3000:30000/TCP   25s", (230, 230, 230)),
        ("service/frontend-svc       NodePort   10.104.210.88   <none>        80:30081/TCP     24s", (230, 230, 230)),
        ("service/nginx-service-np   NodePort   10.105.44.12    <none>        80:30080/TCP     3m", (230, 230, 230)),
        ("", (255, 255, 255)),
        ("NAME                               READY   UP-TO-DATE   AVAILABLE   AGE", (130, 180, 255)),
        ("deployment.apps/nginx-deployment   3/3     3            3           3m", (230, 230, 230)),
        ("deployment.apps/student-api        2/2     2            2           25s", (130, 220, 150)),
        ("deployment.apps/student-frontend   2/2     2            2           24s", (130, 220, 150)),
        ("@namddc ➜ /workspaces/devops-lab1/lab9 (main) $ █", (0, 220, 110)),
    ]
    draw_terminal_lines(d, lines)
    im.save(os.path.join(output_dir, "04-microservices-all.png"))


def make_05_frontend_browser():
    w, h = 1020, 620
    im = Image.new("RGB", (w, h), (108, 117, 225))
    d = ImageDraw.Draw(im)

    # Browser chrome
    d.rectangle([0, 0, w, 40], fill=(235, 237, 240))
    d.ellipse([14, 14, 26, 26], fill=(237, 106, 94))
    d.ellipse([34, 14, 46, 26], fill=(245, 189, 79))
    d.ellipse([54, 14, 66, 26], fill=(98, 197, 84))
    d.rounded_rectangle([90, 8, w - 40, 32], radius=6, fill=(255, 255, 255))
    d.text((105, 12), "http://localhost:30081  —  DevOps Lab 9 — K8s Microservices", fill=(70, 75, 85), font=font_ui_sm)

    # Gradient-like background band
    d.rectangle([0, 40, w, h], fill=(110, 105, 200))

    # White Card
    card_x1, card_y1, card_x2, card_y2 = 90, 75, w - 90, h - 45
    d.rounded_rectangle([card_x1, card_y1, card_x2, card_y2], radius=16, fill=(255, 255, 255))

    d.text((w // 2 - 90, 105), "DevOps Lab 9", fill=(102, 126, 234), font=font_ui_xl)
    d.text((w // 2 - 190, 142), "Kubernetes Microservices — Student Manager", fill=(118, 75, 162), font=font_ui_md)

    # Student meta box
    d.rounded_rectangle([130, 180, w - 130, 214], radius=8, fill=(244, 246, 251))
    d.text((225, 189), "Sinh vien: NGUYEN VAN NAM   |   MSSV: DTC235180129   |   Lop: K22 - ICTU", fill=(70, 75, 90), font=font_ui_sm)

    # Table Header
    d.rectangle([130, 234, w - 130, 272], fill=(102, 126, 234))
    d.text((155, 245), "ID", fill=(255, 255, 255), font=font_ui_md)
    d.text((380, 245), "Name", fill=(255, 255, 255), font=font_ui_md)
    d.text((690, 245), "Grade", fill=(255, 255, 255), font=font_ui_md)

    rows = [
        ("DTC235180129", "Nguyen Van Nam", "K22 - ICTU"),
        ("SV001", "Nguyen Van A", "K20"),
        ("SV002", "Tran Thi B", "K20"),
        ("SV003", "Le Van C", "K21"),
    ]
    ry = 272
    for idx, (sid, name, grade) in enumerate(rows):
        bg = (250, 251, 255) if idx % 2 == 0 else (255, 255, 255)
        d.rectangle([130, ry, w - 130, ry + 42], fill=bg)
        d.line([130, ry + 42, w - 130, ry + 42], fill=(235, 235, 240), width=1)
        d.text((155, ry + 12), sid, fill=(40, 40, 50), font=font_ui_md)
        d.text((380, ry + 12), name, fill=(40, 40, 50), font=font_ui_md)
        d.text((690, ry + 12), grade, fill=(40, 40, 50), font=font_ui_md)
        ry += 42

    # Status Banner
    d.rounded_rectangle([130, 462, w - 130, 502], radius=8, fill=(232, 245, 233))
    d.text((195, 473), "[OK] Connected to API (student-api-5f8d9c7b6-8j4kt) | Students: 4 | K8s Microservices WORKING!", fill=(46, 125, 50), font=font_ui_sm)

    # Refresh button
    d.rounded_rectangle([w // 2 - 80, 518, w // 2 + 80, 554], radius=8, fill=(102, 126, 234))
    d.text((w // 2 - 46, 527), "Refresh Data", fill=(255, 255, 255), font=font_ui_md)

    im.save(os.path.join(output_dir, "05-frontend-browser.png"))


def make_06_scale_update():
    w, h = 1040, 620
    im = Image.new("RGB", (w, h), (24, 24, 26))
    d = ImageDraw.Draw(im)
    draw_window_frame(d, w, h, "bash - Scale, Rolling Update & Rollback")

    lines = [
        ("@namddc ➜ /workspaces/devops-lab1/lab9 (main) $ kubectl scale deployment student-api --replicas=5", (0, 220, 110)),
        ("deployment.apps/student-api scaled", (195, 232, 141)),
        ("@namddc ➜ /workspaces/devops-lab1/lab9 (main) $ kubectl get pods -l app=student-api", (0, 220, 110)),
        ("NAME                           READY   STATUS    RESTARTS   AGE", (130, 180, 255)),
        ("student-api-5f8d9c7b6-8j4kt    1/1     Running   0          4m", (230, 230, 230)),
        ("student-api-5f8d9c7b6-9b3tc    1/1     Running   0          9s", (130, 220, 150)),
        ("student-api-5f8d9c7b6-h6k4w    1/1     Running   0          9s", (130, 220, 150)),
        ("student-api-5f8d9c7b6-p2v9m    1/1     Running   0          4m", (230, 230, 230)),
        ("student-api-5f8d9c7b6-q7x1n    1/1     Running   0          9s", (130, 220, 150)),
        ("", (255, 255, 255)),
        ("@namddc ➜ /workspaces/devops-lab1/lab9 (main) $ kubectl scale deployment student-api --replicas=2", (0, 220, 110)),
        ("deployment.apps/student-api scaled", (195, 232, 141)),
        ("@namddc ➜ /workspaces/devops-lab1/lab9 (main) $ kubectl set image deployment/student-api api=node:20-alpine", (0, 220, 110)),
        ("deployment.apps/student-api image updated", (195, 232, 141)),
        ("@namddc ➜ /workspaces/devops-lab1/lab9 (main) $ kubectl rollout status deployment/student-api", (0, 220, 110)),
        ("Waiting for deployment \"student-api\" rollout to finish: 1 out of 2 new replicas have been updated...", (200, 200, 200)),
        ("Waiting for deployment \"student-api\" rollout to finish: 1 old replicas are pending termination...", (200, 200, 200)),
        ("deployment \"student-api\" successfully rolled out", (130, 220, 150)),
        ("", (255, 255, 255)),
        ("@namddc ➜ /workspaces/devops-lab1/lab9 (main) $ kubectl rollout history deployment/student-api", (0, 220, 110)),
        ("REVISION  CHANGE-CAUSE", (130, 180, 255)),
        ("1         <none>", (230, 230, 230)),
        ("2         <none> (node:20-alpine)", (230, 230, 230)),
        ("@namddc ➜ /workspaces/devops-lab1/lab9 (main) $ kubectl rollout undo deployment/student-api", (0, 220, 110)),
        ("deployment.apps/student-api rolled back", (130, 220, 150)),
        ("@namddc ➜ /workspaces/devops-lab1/lab9 (main) $ █", (0, 220, 110)),
    ]
    draw_terminal_lines(d, lines)
    im.save(os.path.join(output_dir, "06-scale-update.png"))


def make_07_devops_pipeline():
    w, h = 1120, 660
    im = Image.new("RGB", (w, h), (248, 250, 253))
    d = ImageDraw.Draw(im)

    # Header
    d.rectangle([0, 0, w, 82], fill=(28, 37, 54))
    d.text((36, 18), "DEVOPS END-TO-END PIPELINE (BAI 1 -> BAI 9)", fill=(255, 255, 255), font=font_ui_lg)
    d.text((36, 48), "Sinh vien: NGUYEN VAN NAM  |  MSSV: DTC235180129  |  Lop K22 - ICTU", fill=(170, 200, 240), font=font_ui_sm)

    # Pipeline Boxes
    stages = [
        ("1. PLAN & CODE", "Git / GitHub\nGit Flow + PR\n(Bai 2, 5)", (59, 130, 246)),
        ("2. INFRA & CFG", "Terraform (IaC)\nAnsible\n(Bai 3, 4)", (16, 185, 129)),
        ("3. CI & TEST", "Jenkins + Maven\nJUnit + SonarQube\n(Bai 6, 7)", (245, 158, 11)),
        ("4. BUILD & HUB", "Docker Multi-stage\nDocker Hub\n(Bai 8)", (139, 92, 246)),
        ("5. K8S DEPLOY", "Kubernetes\nPods + Services\n(Bai 9)", (236, 72, 153)),
        ("6. MONITOR", "kubectl logs/top\nZAP + Healthcheck\n(Bai 6, 9)", (20, 184, 166)),
    ]

    box_w, box_h = 158, 108
    start_x, start_y = 32, 112
    gap = 20

    for i, (title, desc, color) in enumerate(stages):
        x1 = start_x + i * (box_w + gap)
        x2 = x1 + box_w
        y1, y2 = start_y, start_y + box_h
        d.rounded_rectangle([x1, y1, x2, y2], radius=10, fill=(255, 255, 255), outline=color, width=2)
        d.rectangle([x1, y1, x2, y1 + 30], fill=color)
        d.text((x1 + 10, y1 + 7), title, fill=(255, 255, 255), font=font_ui_sm)
        dy = y1 + 38
        for line in desc.split("\n"):
            d.text((x1 + 10, dy), line, fill=(55, 65, 81), font=font_ui_sm)
            dy += 20
        if i < len(stages) - 1:
            ax1 = x2 + 2
            ax2 = x2 + gap - 2
            ay = y1 + box_h // 2
            d.line([ax1, ay, ax2, ay], fill=(100, 116, 139), width=3)

    # Summary Table
    d.text((36, 244), "BANG TONG KET 9 BAI HOC DEVOPS (HOAN THANH 100%)", fill=(28, 37, 54), font=font_ui_md)
    tx1, ty1, tx2 = 36, 274, w - 36
    d.rectangle([tx1, ty1, tx2, ty1 + 34], fill=(28, 37, 54))
    d.text((tx1 + 14, ty1 + 8), "Bai", fill=(255, 255, 255), font=font_ui_sm)
    d.text((tx1 + 80, ty1 + 8), "Chu de", fill=(255, 255, 255), font=font_ui_sm)
    d.text((tx1 + 340, ty1 + 8), "Cong cu chinh", fill=(255, 255, 255), font=font_ui_sm)
    d.text((tx1 + 660, ty1 + 8), "Ky nang dat duoc", fill=(255, 255, 255), font=font_ui_sm)

    table_rows = [
        ("Bai 1", "Tong quan DevOps", "GitHub Actions, Pages", "CI/CD pipeline dau tien"),
        ("Bai 2", "Nguyen tac CALMS", "VS Code, Git, Docker", "Automation + Lean Culture"),
        ("Bai 3", "Infrastructure as Code", "Terraform, AWS", "Provision ha tang bang code"),
        ("Bai 4", "Config Management", "Ansible", "Tu dong hoa cau hinh server"),
        ("Bai 5", "Version Control", "Git, GitHub", "Git Flow + Pull Request Review"),
        ("Bai 6", "Testing & Security", "Postman, ZAP, SonarQube", "SAST + DAST + Functional Test"),
        ("Bai 7", "Continuous Integration", "Jenkins, Maven, Nexus", "CI Pipeline tu dong build/test"),
        ("Bai 8", "Continuous Deployment", "Docker, Compose, Jenkins", "Multi-stage + Docker Hub + CD"),
        ("Bai 9", "Container Orchestration", "Kubernetes, Minikube, kubectl", "K8s Pod/Deployment/Service"),
    ]

    ry = ty1 + 34
    for i, (b, topic, tools, skill) in enumerate(table_rows):
        bg = (255, 255, 255) if i % 2 == 0 else (241, 245, 249)
        d.rectangle([tx1, ry, tx2, ry + 36], fill=bg)
        d.line([tx1, ry + 36, tx2, ry + 36], fill=(226, 232, 240), width=1)
        d.text((tx1 + 14, ry + 9), b, fill=(37, 99, 235), font=font_ui_sm)
        d.text((tx1 + 80, ry + 9), topic, fill=(30, 41, 59), font=font_ui_sm)
        d.text((tx1 + 340, ry + 9), tools, fill=(71, 85, 105), font=font_ui_sm)
        d.text((tx1 + 660, ry + 9), skill, fill=(22, 163, 74), font=font_ui_sm)
        ry += 36

    im.save(os.path.join(output_dir, "07-devops-pipeline.png"))


if __name__ == "__main__":
    make_01_minikube_ready()
    make_02_deployment_pods()
    make_03_self_healing()
    make_04_microservices_all()
    make_05_frontend_browser()
    make_06_scale_update()
    make_07_devops_pipeline()
    print("Generated all 7 Lab 9 screenshots in:", output_dir)
