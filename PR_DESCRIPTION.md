## Resumen (1 frase)
Configurar Docker Compose con 3 entornos (dev, staging, prod) y migrar variables de entorno de MySQL a PostgreSQL.

## Tipo de cambio
- [x] Chore/CI (configuración, dependencias, pipeline)

## Contexto / Problema
El proyecto no contaba con una configuración de Docker para levantar los servicios necesarios (backend, base de datos, FTP). Además, las variables de entorno aún hacían referencia a MySQL (`DB_HOST`, `DB_USER`, etc.) cuando el stack migró a PostgreSQL. También existían credenciales hardcodeadas en el archivo `.env` que necesitaban rotación por seguridad.

## Solución propuesta
- **Antes:** No existían archivos `docker-compose`, no había `Dockerfile` para el backend, y las variables de entorno apuntaban a MySQL.
- **Después:** Se crearon 3 archivos de Docker Compose (dev, staging, prod) con los servicios `flask`, `postgres`, `ftp` y `nginx` (solo prod). Se actualizaron `.env.example`, `.env` y `backend/config.py` con las nuevas variables `POSTGRES_*` y `FTP_*`. Se creó el `Dockerfile` del backend y se migraron las dependencias de `mysql-connector-python` a `psycopg2-binary`.

## Cómo probarlo (pasos)
1. Clonar la rama `Calderon/45`
2. Copiar `.env.example` a `.env` y completar con valores reales
3. Ejecutar `docker compose up -d`
4. Verificar que los 3 contenedores estén corriendo con `docker compose ps`
5. Deberían aparecer: `broken_tunes_db_dev`, `broken_tunes_ftp_dev`, `broken_tunes_backend_dev` con estado "Started"
6. Para detener: `docker compose down`

## Evidencia
- Los 3 contenedores arrancan correctamente con `docker compose up -d` (probado localmente).
- Output exitoso mostrando los 3 servicios con estado "Started".

## Impacto / Riesgos
- **Cambios rompientes (breaking):** Sí — las variables de entorno cambiaron de `DB_*` a `POSTGRES_*`. Cualquier desarrollador debe actualizar su `.env` local.
- **Migraciones / scripts:** No aplica
- **Seguridad / Privacidad:** Se rotaron credenciales en `.env` y se eliminaron referencias hardcodeadas de MySQL.

## Riesgo percibido
- [x] Bajo

**Motivo:** Son archivos de configuración e infraestructura; no modifican lógica de negocio ni datos de usuarios.

## Checklist antes de pedir review
- [x] Probé localmente los casos principales
- [x] Agregué/actualicé tests o marqué "No aplica" → No aplica (es configuración de infra)
- [x] Pasé linters/formatters (si existen) → No aplica
- [x] Actualicé documentación/README si corresponde
- [x] Vinculé issues: closes #45
- [x] Añadí plan de QA o pasos reproducibles

## Notas para quien revisa (opcional)
- **Archivos clave:** `docker-compose.yml`, `docker-compose.staging.yml`, `docker-compose.prod.yml`, `.env.example`, `backend/config.py`, `backend/Dockerfile`, `requirements.txt`
- **Dudas:** Para producción, se necesita crear la carpeta `nginx/` con el archivo `nginx.conf` cuando se vaya a desplegar. Actualmente está referenciada en el `docker-compose.prod.yml` pero no se creó porque depende de la configuración final del servidor.
