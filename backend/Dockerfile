# Stage 1: Hadolint (Linting de Dockerfile)
FROM hadolint/hadolint:latest-alpine AS hadolint-bin

# Stage 2: Base (Entorno común)
FROM python:3.12-slim-bookworm AS base

# Evitar que pip se queje por root y optimizar variables
ENV PIP_ROOT_USER_ACTION=ignore \
    PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1

# Configuración de usuario no-root
ARG USER_ID=1000
ARG GROUP_ID=1000
RUN groupadd -g ${GROUP_ID} flaskuser && \
    useradd -u ${USER_ID} -g flaskuser -m flaskuser

# Instalación de dependencias del sistema para extensiones C y PDFs (weasyprint)
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc \
    libpq-dev \
    libcairo2 \
    libpango-1.0-0 \
    libpangocairo-1.0-0 \
    libgdk-pixbuf2.0-0 \
    libffi-dev \
    shared-mime-info \
    curl \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Copiar requerimientos e instalar
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# --- STAGE: app (Desarrollo/Ejecución) ---
FROM base AS app
USER flaskuser
COPY --chown=flaskuser:flaskuser . .
EXPOSE 5000
CMD ["python", "run.py"]

# --- STAGE: staging-A (Unittest) ---
FROM base AS unittest
COPY . .
CMD ["python", "-m", "unittest", "discover", "tests"]

# --- STAGE: staging-B (Pytest) ---
FROM base AS pytest
COPY . .
CMD ["pytest", "tests/"]
