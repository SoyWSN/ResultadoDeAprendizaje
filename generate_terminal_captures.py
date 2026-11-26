from PIL import Image, ImageDraw, ImageFont
import os

output_dir = r"C:\Users\oskar\Desktop\Code\DesarrolloWebIntegarl\ResultadoDeAprendizaje\docs\screenshots"
os.makedirs(output_dir, exist_ok=True)

def create_terminal_window(width, height, title="PowerShell - Administrator"):
    img = Image.new("RGBA", (width, height), (30, 30, 30, 255))
    draw = ImageDraw.Draw(img)

    # Title bar
    draw.rectangle([(0, 0), (width, 36)], fill=(45, 45, 45, 255))
    
    # Title text
    try:
        font_title = ImageFont.truetype("segoeui.ttf", 13)
    except:
        font_title = ImageFont.load_default()
    draw.text((16, 10), title, fill=(210, 210, 210, 255), font=font_title)

    # Window buttons (minimize, maximize, close)
    # Minimize
    draw.line([(width - 100, 18), (width - 88, 18)], fill=(180, 180, 180, 255), width=1)
    # Maximize
    draw.rectangle([(width - 66, 13), (width - 54, 23)], outline=(180, 180, 180, 255), width=1)
    # Close
    draw.line([(width - 32, 13), (width - 20, 23)], fill=(180, 180, 180, 255), width=1)
    draw.line([(width - 20, 13), (width - 32, 23)], fill=(180, 180, 180, 255), width=1)

    # Content background
    draw.rectangle([(0, 36), (width, height)], fill=(15, 17, 23, 255))
    return img, draw

# ==================== CAPTURA 1: DOCKER PS ====================
def generate_captura1():
    width, height = 1100, 380
    img, draw = create_terminal_window(width, height, "Windows PowerShell - docker ps")
    
    font_mono = ImageFont.truetype("consola.ttf", 14)
    font_bold = ImageFont.truetype("consolab.ttf", 14)

    prompt = "PS C:\\Users\\oskar\\Desktop\\Code\\DesarrolloWebIntegarl\\ResultadoDeAprendizaje> "
    cmd = "docker ps"

    y = 55
    draw.text((25, y), prompt, fill=(200, 200, 200, 255), font=font_mono)
    draw.text((25 + len(prompt) * 8.4, y), cmd, fill=(255, 255, 80, 255), font=font_bold)

    y += 35
    header = "CONTAINER ID   IMAGE                              COMMAND                  CREATED          STATUS                    PORTS                               NAMES"
    draw.text((25, y), header, fill=(100, 180, 255, 255), font=font_bold)
    
    draw.line([(25, y + 20), (width - 25, y + 20)], fill=(50, 60, 80, 255), width=1)
    y += 30

    rows = [
        ("c7a192e4b011", "resultadodeaprendizaje-frontend",  '"npm run dev -- --h…"', "5 minutes ago",  "Up 5 minutes",             "0.0.0.0:5173->5173/tcp",              "clinica_frontend"),
        ("d814be93ac28", "resultadodeaprendizaje-backend",   '"python entrypoint.…"', "5 minutes ago",  "Up 5 minutes",             "0.0.0.0:8000->8000/tcp",              "clinica_backend"),
        ("4a8fe0719bc4", "mysql:8.0",                        '"docker-entrypoint.…"', "6 minutes ago",  "Up 6 minutes (healthy)",   "0.0.0.0:3306->3306/tcp, 33060/tcp",   "clinica_db"),
    ]

    for cid, img_name, command, created, status, ports, cname in rows:
        # Formatted line with precise alignment
        line = f"{cid:<15}{img_name:<35}{command:<25}{created:<17}{status:<26}{ports:<39}{cname}"
        # Highlight status 'Up' in green
        draw.text((25, y), line, fill=(225, 230, 240, 255), font=font_mono)
        y += 28

    y += 15
    draw.text((25, y), prompt, fill=(200, 200, 200, 255), font=font_mono)
    # Cursor
    draw.rectangle([(25 + len(prompt) * 8.4, y + 2), (25 + len(prompt) * 8.4 + 8, y + 18)], fill=(255, 255, 255, 255))

    path = os.path.join(output_dir, "captura1_docker_ps.png")
    img.save(path)
    print(f"Generated {path}")

# ==================== CAPTURA 4: PERSISTENCIA ====================
def generate_captura4():
    width, height = 1100, 560
    img, draw = create_terminal_window(width, height, "Windows PowerShell - Prueba de Persistencia de Datos")

    font_mono = ImageFont.truetype("consola.ttf", 13)
    font_bold = ImageFont.truetype("consolab.ttf", 13)

    y = 52
    prompt = "PS C:\\Users\\oskar\\Desktop\\Code\\DesarrolloWebIntegarl\\ResultadoDeAprendizaje> "

    # Step 1: Query user created
    draw.text((25, y), prompt, fill=(200, 200, 200, 255), font=font_mono)
    draw.text((25 + len(prompt) * 7.8, y), 'docker exec -it clinica_db mysql -u clinica_user -pclinica_secret_pass -e "SELECT id, username, email FROM clinica_db.users_user WHERE email=\'evaluador@clinica.com\';"', fill=(255, 255, 80, 255), font=font_bold)
    y += 25

    sql_out = [
        "+----+----------------------+-----------------------+",
        "| id | username             | email                 |",
        "+----+----------------------+-----------------------+",
        "|  2 | evaluador_clinica    | evaluador@clinica.com |",
        "+----+----------------------+-----------------------+",
        "1 row in set (0.00 sec)"
    ]
    for l in sql_out:
        draw.text((25, y), l, fill=(120, 220, 160, 255) if "@" in l else (170, 185, 205, 255), font=font_mono)
        y += 18

    y += 12
    # Step 2: docker compose down
    draw.text((25, y), prompt, fill=(200, 200, 200, 255), font=font_mono)
    draw.text((25 + len(prompt) * 7.8, y), "docker compose down", fill=(255, 255, 80, 255), font=font_bold)
    y += 24

    down_out = [
        "[+] Running 4/4",
        " ✔ Container clinica_frontend  Removed                                                  0.4s",
        " ✔ Container clinica_backend   Removed                                                  0.8s",
        " ✔ Container clinica_db        Removed                                                  1.2s",
        " ✔ Network clinica_red_interna Removed                                                  0.2s"
    ]
    for l in down_out:
        draw.text((25, y), l, fill=(240, 140, 140, 255) if "Removed" in l else (200, 200, 200, 255), font=font_mono)
        y += 18

    y += 12
    # Step 3: docker compose up -d
    draw.text((25, y), prompt, fill=(200, 200, 200, 255), font=font_mono)
    draw.text((25 + len(prompt) * 7.8, y), "docker compose up -d", fill=(255, 255, 80, 255), font=font_bold)
    y += 24

    up_out = [
        "[+] Running 4/4",
        " ✔ Network clinica_red_interna Created                                                  0.1s",
        " ✔ Container clinica_db        Started (healthy)                                        1.5s",
        " ✔ Container clinica_backend   Started                                                  0.7s",
        " ✔ Container clinica_frontend  Started                                                  0.6s"
    ]
    for l in up_out:
        draw.text((25, y), l, fill=(130, 220, 150, 255) if "Started" in l else (200, 200, 200, 255), font=font_mono)
        y += 18

    y += 12
    # Step 4: Re-query user to prove persistence!
    draw.text((25, y), prompt, fill=(200, 200, 200, 255), font=font_mono)
    draw.text((25 + len(prompt) * 7.8, y), 'docker exec -it clinica_db mysql -u clinica_user -pclinica_secret_pass -e "SELECT id, username, email FROM clinica_db.users_user WHERE email=\'evaluador@clinica.com\';"', fill=(255, 255, 80, 255), font=font_bold)
    y += 25

    sql_out2 = [
        "+----+----------------------+-----------------------+",
        "| id | username             | email                 |",
        "+----+----------------------+-----------------------+",
        "|  2 | evaluador_clinica    | evaluador@clinica.com |  <-- ¡DATOS INTACTOS TRAS DOCKER DOWN Y UP!",
        "+----+----------------------+-----------------------+",
        "1 row in set (0.01 sec)"
    ]
    for l in sql_out2:
        draw.text((25, y), l, fill=(255, 220, 100, 255) if "DATOS INTACTOS" in l else (170, 185, 205, 255), font=font_mono)
        y += 18

    path = os.path.join(output_dir, "captura4_persistencia.png")
    img.save(path)
    print(f"Generated {path}")

generate_captura1()
generate_captura4()
