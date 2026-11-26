# Imagen base oficial de Python (ligera basada en Debian)
FROM python:3.11-slim

# Evitar que Python genere archivos .pyc y permitir que los logs salgan directamente
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Instalar dependencias del sistema operativo requeridas para compilar paquetes y conectar a MySQL
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc \
    default-libmysqlclient-dev \
    pkg-config \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Directorio de trabajo en el contenedor
WORKDIR /app

# Copiar e instalar dependencias de Python
COPY requirements.txt /app/
RUN pip install --upgrade pip && pip install --no-cache-dir -r requirements.txt

# Copiar el codigo del proyecto Django
COPY . /app/

# Exponer el puerto donde corre Django
EXPOSE 8000

# Ejecutar script de inicio (espera BD, corre migraciones y arranca el servidor)
CMD ["python", "entrypoint.py"]
