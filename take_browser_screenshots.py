from playwright.sync_api import sync_playwright
import time
import os

output_dir = r"C:\Users\oskar\Desktop\Code\DesarrolloWebIntegarl\ResultadoDeAprendizaje\docs\screenshots"
os.makedirs(output_dir, exist_ok=True)

with sync_playwright() as p:
    browser = p.chromium.launch(channel="chrome", headless=True)
    page = browser.new_page(viewport={"width": 1280, "height": 800})

    # Captura 2: Frontend React
    print("Navigating to Frontend http://localhost:5173...")
    page.goto("http://localhost:5173", wait_until="networkidle")
    time.sleep(2)
    frontend_path = os.path.join(output_dir, "captura2_frontend.png")
    page.screenshot(path=frontend_path)
    print(f"Saved: {frontend_path}")

    # Captura 3: Backend Swagger
    print("Navigating to Swagger http://localhost:8000/swagger/...")
    page.goto("http://localhost:8000/swagger/", wait_until="networkidle")
    time.sleep(2)
    swagger_path = os.path.join(output_dir, "captura3_backend_swagger.png")
    page.screenshot(path=swagger_path)
    print(f"Saved: {swagger_path}")

    # Captura 4a: Register page
    print("Navigating to Register page http://localhost:5173/register...")
    page.goto("http://localhost:5173/register", wait_until="networkidle")
    time.sleep(1)
    register_path = os.path.join(output_dir, "captura4_registro.png")
    page.screenshot(path=register_path)
    print(f"Saved: {register_path}")

    browser.close()
    print("All browser screenshots captured successfully!")
