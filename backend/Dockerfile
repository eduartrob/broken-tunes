# backend/Dockerfile
# Imagen Docker para el backend Flask de Broken Tunes

FROM python:3.13-slim

# Directorio de trabajo dentro del contenedor
WORKDIR /app

# Copiar dependencias e instalarlas primero (mejor cache de Docker)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiar el resto del código del backend
COPY . .

# Variables de entorno por defecto (se sobreescriben con docker-compose)
ENV FLASK_APP=run.py
ENV FLASK_ENV=dev
ENV PYTHONPATH=/app

# Puerto que expone el contenedor
EXPOSE 5000

# Comando de arranque
CMD ["python", "run.py"]
