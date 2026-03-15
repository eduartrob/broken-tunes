# backend/Dockerfile
# Imagen base de Python ligera
FROM python:3.11-slim

# Directorio de trabajo dentro del contenedor
WORKDIR /app

# Copiar dependencias e instalarlas primero (para aprovechar caché de Docker)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiar el resto del código del backend
COPY . .

# Puerto que expone Flask
EXPOSE 5000

# Variable de entorno para Flask
ENV FLASK_APP=app

# Comando para arrancar el servidor
# En dev se usa el servidor de desarrollo de Flask
# En prod se debería usar gunicorn (ya incluido en requirements.txt)
CMD ["python", "-m", "flask", "run", "--host=0.0.0.0", "--port=5000"]
