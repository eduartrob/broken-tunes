# 📦 BACKLOG DE ISSUES - BACKEND BROKEN TUNES v2.0.0

A continuación se presentan las 14 issues necesarias para abarcar el alcance completo del backend, usando la plantilla completa de GitHub proporcionada.

---

## ⚙️ FASE 1: INFRAESTRUCTURA Y BASE DE DATOS

### [TASK] Configurar entornos Docker (Dev, Staging, Prod)
**Categoría:** Tarea general / mejora
**Resumen:** Crear docker-compose.yml con 3 entornos.
**Descripción detallada:**
- Qué pasó: Se requiere separar los entornos para el nuevo stack (Flask, PostgreSQL, FTP).
- Dónde: Raíz del proyecto y carpeta `backend/`.
- Archivos a crear: `docker-compose.yml` (dev), `docker-compose.staging.yml`, `docker-compose.prod.yml`, `.env.example`.
- Variables: `POSTGRES_HOST`, `FTP_HOST`, `FLASK_ENV`, `SECRET_KEY`, etc.
**Ubicación concreta:** `backend/docker-compose*.yml`, `backend/.env.example`
**¿Exposición pública?:** No
**Urgencia / Prioridad:** Alta
**Acciones inmediatas sugeridas:**
- [x] Crear ticket de seguimiento con plan de mitigación
**Acciones ya realizadas:** No
**Impacto estimado:** Estabilidad de los despliegues.
**Persona o equipo responsable sugerido:** Equipo de Desarrollo / Eduardo
**Estimación de esfuerzo:** 4h
**Pasos siguientes recomendados:** Validar que los contenedores se comunican en su red interna.
**Evidencia / enlaces / logs:** _No response_
**¿Puedes ayudar con la solución?:**
- [x] Puedo colaborar escribiendo el fix / PR
**Notas adicionales:** _No response_

---

### [TASK] Migraciones y Modelos en PostgreSQL (Alembic)
**Categoría:** Tarea general / mejora
**Resumen:** Ejecutar Flask-Migrate y configurar esquema de BD inicial en PostgreSQL.
**Descripción detallada:**
- Qué pasó: Rediseño desde MySQL hacia PostgreSQL usando SQLAlchemy. Faltan migrar físicamente las tablas en el contenedor de BD.
- Dónde: `backend/migrations/` y `backend/app/models/`
**Ubicación concreta:** `backend/run.py` · rama: `dev`
**¿Exposición pública?:** No
**Urgencia / Prioridad:** Alta
**Acciones inmediatas sugeridas:**
- [x] Crear ticket de seguimiento con plan de mitigación
**Acciones ya realizadas:** No
**Impacto estimado:** Central para la persistencia de datos (usuarios, listas, canciones).
**Persona o equipo responsable sugerido:** Eduardo
**Estimación de esfuerzo:** 2h
**Pasos siguientes recomendados:**
1. Levantar DB en Docker.
2. Ejecutar `flask db upgrade` dentro del app container.
**Evidencia / enlaces / logs:** Ver Issue #46 (Completada previamente).
**¿Puedes ayudar con la solución?:**
- [x] Puedo colaborar escribiendo el fix / PR
**Notas adicionales:** _No response_

---

### [TASK] Implementar Healthchecks para Contenedores Docker
**Categoría:** Tarea general / mejora
**Resumen:** Agregar healthchecks a servicios de Flask, Postgres y FTP.
**Descripción detallada:**
- Qué pasó: Los contenedores Docker no tienen forma de autorrecuperarse o de indicar que fallaron internamente.
- Dónde: Archivos `docker-compose*.yml`
**Ubicación concreta:** `backend/docker-compose.yml`
**¿Exposición pública?:** No
**Urgencia / Prioridad:** Media
**Acciones inmediatas sugeridas:**
- [x] Crear ticket de seguimiento con plan de mitigación
**Acciones ya realizadas:** No
**Impacto estimado:** Afecta a todos los entornos; previene la caída en cascada de servicios.
**Persona o equipo responsable sugerido:** Equipo de Desarrollo
**Estimación de esfuerzo:** 2h
**Pasos siguientes recomendados:**
Añadir bloque `healthcheck` a servicios: postgres (pg_isready), ftp (ping al puerto 21), flask (curl al `/api/health`).
**Evidencia / enlaces / logs:** _No response_
**¿Puedes ayudar con la solución?:**
- [x] Puedo colaborar escribiendo el fix / PR
**Notas adicionales:** _No response_

---

## 🧠 FASE 2: DESARROLLO DEL BACKEND MVC (FLASK)

### [TASK] Controladores y Rutas de Autenticación (Auth)
**Categoría:** Tarea general / mejora
**Resumen:** Implementar endpoints de Registro, Login y JWT en Flask.
**Descripción detallada:**
- Qué pasó: Falta la capa lógica de autenticación tras la migración a v2.0.0.
- Dónde: Controladores y rutas bajo `/api/auth/`
- Detalles: Hashear con `bcrypt`, generar JWT, y la regla de negocio crítica de crear listas "Todas las canciones" y "Favoritas" por defecto al registrarse.
**Ubicación concreta:** `backend/app/controllers/authController.py` y `authRoutes.py`
**¿Exposición pública?:** No (API protegida internamente)
**Urgencia / Prioridad:** Alta
**Acciones inmediatas sugeridas:**
- [x] Crear ticket de seguimiento con plan de mitigación
**Acciones ya realizadas:** No
**Impacto estimado:** Acceso de usuarios; bloqueante para el Frontend.
**Persona o equipo responsable sugerido:** Sujey
**Estimación de esfuerzo:** 4h
**Pasos siguientes recomendados:**
1. Modelar lógica de bcrypt en Model/Controller.
2. Integrar flask-jwt-extended.
**Evidencia / enlaces / logs:** Relacionado a Issue #47 original.
**¿Puedes ayudar con la solución?:**
- [x] Puedo colaborar escribiendo el fix / PR
**Notas adicionales:** _No response_

---

### [TASK] Controladores y CRUD de Canciones + FTP
**Categoría:** Tarea general / mejora
**Resumen:** Lógica para CRUD de canciones y sincronización con servidor FTP.
**Descripción detallada:**
- Qué pasó: Es necesario crear la lógica que reciba el `.mp3` subido, lo transfiera al contenedor FTP local via la red de Docker, y guarde la URL en PostgreSQL.
- Dónde: Rutas en `/api/songs/`
**Ubicación concreta:** `backend/app/controllers/songController.py` y `songRoutes.py`
**¿Exposición pública?:** No
**Urgencia / Prioridad:** Alta
**Acciones inmediatas sugeridas:**
- [x] Crear ticket de seguimiento con plan de mitigación
**Acciones ya realizadas:** No
**Impacto estimado:** Funcionalidad principal del sistema (rockola digital).
**Persona o equipo responsable sugerido:** Eduardo
**Estimación de esfuerzo:** 5h
**Pasos siguientes recomendados:** Implementar validación estricta de extensiones de audio permitidas.
**Evidencia / enlaces / logs:** Relacionado a Issue #48 original.
**¿Puedes ayudar con la solución?:**
- [x] Puedo colaborar escribiendo el fix / PR
**Notas adicionales:** _No response_

---

### [TASK] Controladores de Listas de Reproducción
**Categoría:** Tarea general / mejora
**Resumen:** Endpoints REST para crear y gestionar listas de reproducción N:M.
**Descripción detallada:**
- Qué pasó: El backend requiere exponer rutas para que un Frontend consulte las listas de un usuario y permita agregar/quitar IDs de canciones a una lista.
**Ubicación concreta:** `backend/app/controllers/listSongController.py`
**¿Exposición pública?:** No
**Urgencia / Prioridad:** Media
**Acciones inmediatas sugeridas:**
- [x] Crear ticket de seguimiento con plan de mitigación
**Acciones ya realizadas:** No
**Impacto estimado:** Experiencia de usuario (gestión de música preferida).
**Persona o equipo responsable sugerido:** Equipo de Desarrollo
**Estimación de esfuerzo:** 3h
**Pasos siguientes recomendados:** Asegurar que las listas "isDefault" no puedan ser borradas.
**Evidencia / enlaces / logs:** _No response_
**¿Puedes ayudar con la solución?:**
- [x] Puedo colaborar escribiendo el fix / PR
**Notas adicionales:** _No response_

---

### [TASK] Evolutivo: Soporte de Carátulas (Imágenes) para Canciones
**Categoría:** Tarea general / mejora
**Resumen:** Permitir subir archivo de imagen JPG/PNG junto con la canción original.
**Descripción detallada:**
- Qué pasó: Se requiere mejorar visualmente el Frontend enviándole una URL de carátula proveniente del servidor FTP.
- Dónde: Tabla `song` y endpoint `POST /api/songs`
**Ubicación concreta:** `backend/app/models/songModel.py`
**¿Exposición pública?:** No
**Urgencia / Prioridad:** Baja (Evolutivo)
**Acciones inmediatas sugeridas:**
- [x] Crear ticket de seguimiento con plan de mitigación
**Acciones ya realizadas:** No
**Impacto estimado:** Impacto positivo a usuarios de la UI; requiere pequeña migración en BD (nuevo campo `imageFtpPath`).
**Persona o equipo responsable sugerido:** Equipo de Desarrollo
**Estimación de esfuerzo:** 3h
**Pasos siguientes recomendados:**
1. Crear migración Alembic.
2. Modificar el controlador upload para aceptar multipart formData múltiple.
**Evidencia / enlaces / logs:** _No response_
**¿Puedes ayudar con la solución?:**
- [x] Puedo colaborar escribiendo el fix / PR
**Notas adicionales:** _No response_

---

## 🧪 FASE 3: TESTING Y ASEGURAMIENTO DE CALIDAD CONTÍNUA

### [TASK] Establecer 20 Pruebas de Regresión Integradas
**Categoría:** Tarea general / mejora
**Resumen:** Desarrollar 20 pruebas de regresión usando Pytest en el backend MVC.
**Descripción detallada:**
- Qué pasó: Tras refactorizar la base a la v2.0.0, es imperativo garantizar que el comportamiento base del negocio no se haya roto (ej. lectura continua de MP3).
- Dónde: Módulo de tests automáticos.
**Ubicación concreta:** `backend/tests/regression/`
**¿Exposición pública?:** No
**Urgencia / Prioridad:** Alta
**Acciones inmediatas sugeridas:**
- [x] Crear ticket de seguimiento con plan de mitigación
**Acciones ya realizadas:** No
**Impacto estimado:** Protección contra deuda técnica y bugs regresivos post-refactor.
**Persona o equipo responsable sugerido:** Eduardo / Sujey
**Estimación de esfuerzo:** 4h
**Pasos siguientes recomendados:** Integrar `pytest-flask` y conectarlo a una BD sqlite en memoria temporal.
**Evidencia / enlaces / logs:** Relacionado a Issue #49.
**¿Puedes ayudar con la solución?:**
- [x] Puedo colaborar escribiendo el fix / PR
**Notas adicionales:** _No response_

---

### [TASK] Pruebas Unitarias de Backend HTTP Flask (10 tests)
**Categoría:** Tarea general / mejora
**Resumen:** Pruebas contra controladores HTTP, validación JWT y códigos de estado.
**Descripción detallada:**
- Qué pasó: Los handlers de las rutas HTTP necesitan validación de malformaciones de JSON o tokens expirados/inexistentes.
**Ubicación concreta:** `backend/tests/api/`
**¿Exposición pública?:** No
**Urgencia / Prioridad:** Media
**Acciones inmediatas sugeridas:**
- [x] Crear ticket de seguimiento con plan de mitigación
**Acciones ya realizadas:** No
**Impacto estimado:** Calidad y robustez del código Flask.
**Persona o equipo responsable sugerido:** Equipo de Desarrollo
**Estimación de esfuerzo:** 2h
**Pasos siguientes recomendados:** Mockeos de controladores independientes.
**Evidencia / enlaces / logs:** _No response_
**¿Puedes ayudar con la solución?:**
- [x] Puedo colaborar escribiendo el fix / PR
**Notas adicionales:** _No response_

---

### [TASK] Pruebas Unitarias de Base de Datos PostgreSQL (10 tests)
**Categoría:** Tarea general / mejora
**Resumen:** Pruebas de comportamiento sobre operaciones ORM de SQLAlchemy.
**Descripción detallada:**
- Qué pasó: Necesitamos probar reglas estrictas de BD (cascadas OnDelete, creación automática de Listas predeterminadas al instanciar usuarios).
**Ubicación concreta:** `backend/tests/db/`
**¿Exposición pública?:** No
**Urgencia / Prioridad:** Media
**Acciones inmediatas sugeridas:**
- [x] Crear ticket de seguimiento con plan de mitigación
**Acciones ya realizadas:** No
**Impacto estimado:** Integridad de datos en Postgres.
**Persona o equipo responsable sugerido:** Equipo de Desarrollo
**Estimación de esfuerzo:** 2h
**Pasos siguientes recomendados:** Implementar fixtures limpias (setup/teardown de la DB en cada test).
**Evidencia / enlaces / logs:** _No response_
**¿Puedes ayudar con la solución?:**
- [x] Puedo colaborar escribiendo el fix / PR
**Notas adicionales:** _No response_

---

### [TASK] Pruebas Unitarias/Integración de Sistema FTP (10 tests)
**Categoría:** Tarea general / mejora
**Resumen:** Pruebas de operaciones sobre subida, lectura y borrado de streams FTP.
**Descripción detallada:**
- Qué pasó: Se requiere asegurar que no queden archivos huérfanos localmente ni en FTP en caso de error en base de datos.
**Ubicación concreta:** `backend/tests/ftp/`
**¿Exposición pública?:** No
**Urgencia / Prioridad:** Alta
**Acciones inmediatas sugeridas:**
- [x] Crear ticket de seguimiento con plan de mitigación
**Acciones ya realizadas:** No
**Impacto estimado:** Correcto funcionamiento del disco duro local y prevención de saturación E/S.
**Persona o equipo responsable sugerido:** Equipo de Desarrollo
**Estimación de esfuerzo:** 3h
**Pasos siguientes recomendados:** Mockear la librería ftplib nativa de python en Pytest.
**Evidencia / enlaces / logs:** _No response_
**¿Puedes ayudar con la solución?:**
- [x] Puedo colaborar escribiendo el fix / PR
**Notas adicionales:** _No response_

---

### [TASK] Pruebas de Sistema / End to End Backend (30 tests)
**Categoría:** Tarea general / mejora
**Resumen:** Tests de flujos completos que orquestan Flask + Postgres + FTP simultáneamente.
**Descripción detallada:**
- Qué pasó: Escenarios de usuario completos: Ej. Usuario entra -> Sube MP3 -> Se asigna a lista -> Borra el MP3 -> Verificación de limpieza total en BD y FTP.
**Ubicación concreta:** `backend/tests/e2e/`
**¿Exposición pública?:** No
**Urgencia / Prioridad:** Baja
**Acciones inmediatas sugeridas:**
- [x] Crear ticket de seguimiento con plan de mitigación
**Acciones ya realizadas:** No
**Impacto estimado:** Prevención a gran escala de errores sistémicos antes del deploy.
**Persona o equipo responsable sugerido:** Equipo de QA / Desarrollo
**Estimación de esfuerzo:** 5h
**Pasos siguientes recomendados:** Crear docker-compose especial para tests E2E y conectarlo a un runner de CI.
**Evidencia / enlaces / logs:** _No response_
**¿Puedes ayudar con la solución?:**
- [x] Puedo colaborar escribiendo el fix / PR
**Notas adicionales:** _No response_

---

## 📝 FASE 4: INTEGRACIÓN Y DOCUMENTACIÓN

### [TASK] Configurar CORS del Backend a especificaciones del Frontend
**Categoría:** Tarea general / mejora
**Resumen:** Integrar configuración de Flask-CORS alineada con los puertos/métodos del equipo FE.
**Descripción detallada:**
- Qué pasó: Peticiones `OPTIONS` / pre-flight pueden fallar si el Frontend y Backend trabajan en diferentes hosts locales durante dev.
**Ubicación concreta:** `backend/app/__init__.py`
**¿Exposición pública?:** Sí (Expone cabeceras públicas HTTP)
**Urgencia / Prioridad:** Alta
**Acciones inmediatas sugeridas:**
- [x] Crear ticket de seguimiento con plan de mitigación
**Acciones ya realizadas:** No
**Impacto estimado:** Bloqueo principal para que FE pueda consumir la API.
**Persona o equipo responsable sugerido:** Eduardo
**Estimación de esfuerzo:** 1h
**Pasos siguientes recomendados:** Validar que los Origins en ambiente PROD y STAGING sean dinámicos por `.env`.
**Evidencia / enlaces / logs:** _No response_
**¿Puedes ayudar con la solución?:**
- [x] Puedo colaborar escribiendo el fix / PR
**Notas adicionales:** _No response_

---

### [TASK] Documentación Técnica de API (Autenticación y Rutas)
**Categoría:** Tarea general / mejora
**Resumen:** Proveer guías y colecciones Postman exportadas de los endpoints v2.
**Descripción detallada:**
- Qué pasó: A pesar de que el rediseño está documentado en `CONTEXTO_PROYECTO.md`, el equipo de frontend necesita ejemplos exactos del body JSON para interactuar y enviar las imágenes.
**Ubicación concreta:** `docs/API_DOCUMENTATION.md` o archivo JSON/YAML exportado.
**¿Exposición pública?:** No (Documentación interna)
**Urgencia / Prioridad:** Media
**Acciones inmediatas sugeridas:**
- [x] Crear ticket de seguimiento con plan de mitigación
**Acciones ya realizadas:** No
**Impacto estimado:** Dependencia vital para el equipo de Desarrollo UI Frontend.
**Persona o equipo responsable sugerido:** Karla
**Estimación de esfuerzo:** 2h
**Pasos siguientes recomendados:** Incluir los detalles del header `Authorization: Bearer <token>`
**Evidencia / enlaces / logs:** _No response_
**¿Puedes ayudar con la solución?:**
- [x] Puedo colaborar escribiendo el fix / PR
**Notas adicionales:** _No response_
