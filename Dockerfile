# Dockerfile para la aplicación Python
# Este archivo define cómo construir la imagen Docker

# Usar imagen base de Python 3.9 (ligera)
FROM python:3.9-slim

# Información del mantenedor
LABEL maintainer="estudiante@practica.com"
LABEL description="Aplicación simple para práctica CI/CD"

# Crear directorio de trabajo dentro del contenedor
WORKDIR /app

# Copiar archivos de la aplicación al contenedor
COPY app.py .
COPY test_app.py .

# (Opcional) Si tuvieras requirements.txt, descoméntalo:
# COPY requirements.txt .
# RUN pip install --no-cache-dir -r requirements.txt

# Exponer el puerto (si fuera una API web)
# EXPOSE 8080

# Comando que se ejecuta al iniciar el contenedor
CMD ["python", "app.py"]
