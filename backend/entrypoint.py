import os
import sys
import time
import socket
import subprocess

def wait_for_db():
    engine = os.environ.get('DB_ENGINE', 'mysql')
    if engine == 'sqlite':
        print("Using SQLite database. No waiting required.")
        return

    host = os.environ.get('DB_HOST', 'db')
    port = int(os.environ.get('DB_PORT', '3306'))
    print(f"Esperando que la base de datos este disponible en {host}:{port}...")

    start = time.time()
    while True:
        try:
            with socket.create_connection((host, port), timeout=2):
                print(f"Base de datos {host}:{port} conectada con exito.")
                time.sleep(2)
                break
        except OSError:
            if time.time() - start > 90:
                print("Tiempo de espera agotado al conectar con la base de datos.")
                sys.exit(1)
            time.sleep(1)

def run_migrations():
    print("Ejecutando migraciones de Django...")
    subprocess.run([sys.executable, "manage.py", "makemigrations", "--noinput"], check=False)
    subprocess.run([sys.executable, "manage.py", "migrate", "--noinput"], check=True)

def start_server():
    print("Iniciando servidor Django en 0.0.0.0:8000...")
    os.execvp(sys.executable, [sys.executable, "manage.py", "runserver", "0.0.0.0:8000"])

if __name__ == '__main__':
    wait_for_db()
    run_migrations()
    start_server()
