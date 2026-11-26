# Proyecto Orquestado con Docker: Clínica Full Stack

Proyecto Full Stack integral empaquetado y orquestado mediante **Docker** y **Docker Compose**. Combina un backend en **Django REST Framework** con autenticación **JWT** y documentación interactiva **Swagger/OpenAPI**, una base de datos relacional **MySQL 8.0** con persistencia mediante volúmenes, y un frontend SPA en **React (Vite)** con **Semantic UI**.

Cualquier persona puede ejecutar el sistema completo con **un solo comando**, sin necesidad de tener instalado Python, Node.js ni MySQL en su máquina.

---

## 🏗️ Arquitectura de Contenedores

El sistema levanta 3 contenedores conectados mediante una red interna privada de Docker (`clinica_red_interna`):

1. **`clinica_db` (Base de Datos MySQL 8.0)**:
   - Puerto expuesto: `3306`.
   - Persistencia de datos mediante el volumen nombrado `clinica_datos_mysql` montado en `/var/lib/mysql`.
   - Incluye *healthcheck* para garantizar que esté listo para aceptar conexiones antes de iniciar el backend.
2. **`clinica_backend` (Backend Django REST Framework)**:
   - Puerto expuesto: `8000`.
   - Conector MySQL configurado con dependencias de sistema Linux (`default-libmysqlclient-dev`, `pkg-config`, `gcc`).
   - Script de entrada que espera la base de datos, ejecuta las migraciones automáticamente e inicia el servidor en `0.0.0.0:8000`.
   - Documentación Swagger disponible en `http://localhost:8000/swagger/`.
3. **`clinica_frontend` (Frontend React + Vite)**:
   - Puerto expuesto: `5173`.
   - Configurado para escuchar en todas las interfaces de red (`0.0.0.0`) para permitir el acceso desde el navegador del host.
   - SPA disponible en `http://localhost:5173/`.

---

## 🚀 Puesta en Marcha con Docker (Recomendado)

### 1. Prerrequisitos
- Tener instalado y abierto **Docker Desktop** (en Windows/Mac) o el servicio de **Docker** (en Linux).

### 2. Configurar variables de entorno
Crea o verifica el archivo `.env` en la raíz del proyecto (puedes basarte en `.env.example`):
```env
MYSQL_ROOT_PASSWORD=root_password_123
MYSQL_DATABASE=clinica_db
MYSQL_USER=clinica_user
MYSQL_PASSWORD=clinica_secret_pass

SECRET_KEY=django-insecure-docker-orchestrated-key-clinica-2026
DEBUG=True
```

### 3. Levantar todo el sistema con un solo comando
Ejecuta en la terminal de la raíz del proyecto:
```bash
docker compose up --build
```
*(O añade `-d` para ejecutar en segundo plano: `docker compose up --build -d`)*

### 4. Acceso a las aplicaciones
- **Frontend (React)**: [http://localhost:5173](http://localhost:5173)
- **Backend API (Swagger Docs)**: [http://localhost:8000](http://localhost:8000) o [http://localhost:8000/swagger/](http://localhost:8000/swagger/)
- **Panel Administrativo Django**: [http://localhost:8000/admin/](http://localhost:8000/admin/)

---

## 🧪 Guía para las Capturas de la Práctica

Para cumplir con los entregables solicitados en el PDF de la práctica:

### Captura 1: Contenedores corriendo (`docker ps`)
Con los contenedores levantados, abre una terminal y ejecuta:
```bash
docker ps
```
Debe mostrar los 3 contenedores (`clinica_frontend`, `clinica_backend`, `clinica_db`) con estado **Up**.

### Captura 2: El Frontend en el Navegador
Abre en tu navegador la URL:
```
http://localhost:5173
```
Toma captura de la página de inicio o de login de la aplicación React.

### Captura 3: El Backend en el Navegador (Swagger API)
Abre en tu navegador la URL:
```
http://localhost:8000/swagger/
```
Toma captura de la interfaz interactiva de Swagger UI mostrando los endpoints de la API (`/api/v1/auth/...`, `/api/v1/users/`, etc.).

### Captura 4: Prueba de Fuego (Persistencia de Datos)
1. En el frontend ([http://localhost:5173/register](http://localhost:5173/register)), registra un nuevo usuario (ej: `prueba@clinica.com`).
2. Apaga los contenedores con:
   ```bash
   docker compose down
   ```
3. Vuelve a encenderlos con:
   ```bash
   docker compose up -d
   ```
4. Recarga la página o inicia sesión con el usuario recién registrado en [http://localhost:5173/login](http://localhost:5173/login). El usuario sigue existiendo gracias al volumen nombrado `clinica_datos_mysql`.

---

## 🛑 Detener y Limpiar Contenedores

- **Detener los contenedores (conservando la información de la base de datos)**:
  ```bash
  docker compose down
  ```
- **Detener y eliminar también los volúmenes (reiniciar la base de datos desde cero)**:
  ```bash
  docker compose down -v
  ```

---

## 🛠️ Ejecución Local Alternativa (Sin Docker)

<details>
<summary>Haga clic para ver los pasos manuales sin Docker</summary>

### 1. Backend (Django)
```bash
cd backend
python -m venv venv
.\venv\Scripts\Activate.ps1  # En Windows
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

### 2. Frontend (React)
```bash
cd frontend
npm install
npm run dev
```
</details>
