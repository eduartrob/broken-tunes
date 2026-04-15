# 📦 BACKLOG DE ISSUES - BROKEN TUNES v2.0.0 (SEPARADO POR ROL)

*Usa estos bloques para copiar y pegar directamente como Issues nuevas en tu repositorio.*

---

# 👨‍💻 TAREAS PARA EDUARDO PALOMEQUE
*(Infraestructura, DevOps, Storage y Testing E2E)*

---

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
**Persona o equipo responsable sugerido:** @eduartrob
**Estimación de esfuerzo:** 1.5h
**Pasos siguientes recomendados:** Validar que los contenedores se comunican en su red interna.
**Evidencia / enlaces / logs:** _No response_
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
**Ubicación concreta:** [backend/docker-compose.yml](file:///home/eduartrob/Documentos/mantenimientoSoftware/bootcamp-mantenimiento-equipo-f/backend/docker-compose.yml)
**¿Exposición pública?:** No
**Urgencia / Prioridad:** Media
**Acciones inmediatas sugeridas:**
- [x] Crear ticket de seguimiento con plan de mitigación
**Acciones ya realizadas:** No
**Impacto estimado:** Afecta a todos los entornos; previene la caída en cascada de servicios.
**Persona o equipo responsable sugerido:** @eduartrob
**Estimación de esfuerzo:** 1h
**Pasos siguientes recomendados:**
Añadir bloque `healthcheck` a servicios: postgres (pg_isready), ftp (ping al puerto 21), flask (curl al `/api/health`).
**Evidencia / enlaces / logs:** _No response_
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
**Ubicación concreta:** [backend/app/controllers/songController.py](file:///home/eduartrob/Documentos/mantenimientoSoftware/bootcamp-mantenimiento-equipo-f/backend/app/controllers/songController.py) y `songRoutes.py`
**¿Exposición pública?:** No
**Urgencia / Prioridad:** Alta
**Acciones inmediatas sugeridas:**
- [x] Crear ticket de seguimiento con plan de mitigación
**Acciones ya realizadas:** No
**Impacto estimado:** Funcionalidad principal del sistema (rockola digital).
**Persona o equipo responsable sugerido:** @eduartrob
**Estimación de esfuerzo:** 2h
**Pasos siguientes recomendados:** Implementar validación estricta de extensiones de audio permitidas.
**Evidencia / enlaces / logs:** Relacionado a Issue #48 original.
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
**Persona o equipo responsable sugerido:** @eduartrob
**Estimación de esfuerzo:** 1.5h
**Pasos siguientes recomendados:** Mockear la librería ftplib nativa de python en Pytest.
**Evidencia / enlaces / logs:** Ver Matriz de Pruebas v2.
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
**Persona o equipo responsable sugerido:** @eduartrob
**Estimación de esfuerzo:** 2h
**Pasos siguientes recomendados:** Crear docker-compose especial para tests E2E y conectarlo a un runner de CI.
**Evidencia / enlaces / logs:** _No response_
**¿Puedes ayudar con la solución?:**
- [x] Puedo colaborar escribiendo el fix / PR
**Notas adicionales:** _No response_

---

### [TASK] Configurar CORS del Backend a especificaciones del Frontend
**Categoría:** Tarea general / mejora
**Resumen:** Integrar configuración de Flask-CORS alineada con los puertos/métodos del equipo FE.
**Descripción detallada:**
- Qué pasó: Peticiones `OPTIONS` / pre-flight pueden fallar si el Frontend y Backend trabajan en diferentes hosts locales durante dev.
**Ubicación concreta:** [backend/app/__init__.py](file:///home/eduartrob/Documentos/mantenimientoSoftware/bootcamp-mantenimiento-equipo-f/backend/app/__init__.py)
**¿Exposición pública?:** Sí (Expone cabeceras HTTP)
**Urgencia / Prioridad:** Alta
**Acciones inmediatas sugeridas:**
- [x] Crear ticket de seguimiento con plan de mitigación
**Acciones ya realizadas:** No
**Impacto estimado:** Bloqueo principal para que FE pueda consumir la API.
**Persona o equipo responsable sugerido:** @eduartrob
**Estimación de esfuerzo:** 0.5h
**Pasos siguientes recomendados:** Validar que los Origins en ambiente PROD y STAGING sean dinámicos por `.env`.
**Evidencia / enlaces / logs:** _No response_
**¿Puedes ayudar con la solución?:**
- [x] Puedo colaborar escribiendo el fix / PR
**Notas adicionales:** _No response_

---

### [TASK] Framework de Pruebas de Regresión Integradas (Backend Base)
**Categoría:** Tarea general / mejora
**Resumen:** Desarrollar armazón y mitad de pruebas de regresión usando Pytest.
**Descripción detallada:**
- Qué pasó: Tras refactorizar la base a la v2.0.0, es imperativo garantizar que el comportamiento base del negocio no se haya roto (ej. lectura continua de MP3).
- Dónde: Setup principal del módulo de tests automáticos.
**Ubicación concreta:** `backend/tests/regression/`
**¿Exposición pública?:** No
**Urgencia / Prioridad:** Alta
**Acciones inmediatas sugeridas:**
- [x] Crear ticket de seguimiento con plan de mitigación
**Acciones ya realizadas:** No
**Impacto estimado:** Protección contra deuda técnica y bugs regresivos.
**Persona o equipo responsable sugerido:** @eduartrob
**Estimación de esfuerzo:** 1.5h
**Pasos siguientes recomendados:** Setup de `pytest.ini` e integración inicial.
**Evidencia / enlaces / logs:** Relacionado a Issue #49.
**¿Puedes ayudar con la solución?:**
- [x] Puedo colaborar escribiendo el fix / PR
**Notas adicionales:** Trabajo compartido con Sujey.

<br><br>

---

# 👩‍💻 TAREAS PARA SUJEY CALDERÓN
*(Controladores lógicos, Autenticación, Pruebas API y BD)*

---

### [TASK] Controladores y Rutas de Autenticación (Auth)
**Categoría:** Tarea general / mejora
**Resumen:** Implementar endpoints de Registro, Login y JWT en Flask.
**Descripción detallada:**
- Qué pasó: Falta la capa lógica de autenticación tras la migración a v2.0.0.
- Dónde: Controladores y rutas bajo `/api/auth/`
- Detalles: Hashear con `bcrypt`, generar JWT, y crear listas "Todas las canciones" y "Favoritas" por defecto al registrarse.
**Ubicación concreta:** [backend/app/controllers/authController.py](file:///home/eduartrob/Documentos/mantenimientoSoftware/bootcamp-mantenimiento-equipo-f/backend/app/controllers/authController.py) y `authRoutes.py`
**¿Exposición pública?:** No (API protegida)
**Urgencia / Prioridad:** Alta
**Acciones inmediatas sugeridas:**
- [x] Crear ticket de seguimiento con plan de mitigación
**Acciones ya realizadas:** No
**Impacto estimado:** Acceso de usuarios; bloqueante para el Frontend.
**Persona o equipo responsable sugerido:** @SujeyCalderon
**Estimación de esfuerzo:** 2h
**Pasos siguientes recomendados:**
1. Modelar lógica de bcrypt.
2. Integrar flask-jwt-extended.
**Evidencia / enlaces / logs:** Relacionado a Issue #47 original.
**¿Puedes ayudar con la solución?:**
- [x] Puedo colaborar escribiendo el fix / PR
**Notas adicionales:** _No response_

---

### [TASK] Controladores de Listas de Reproducción
**Categoría:** Tarea general / mejora
**Resumen:** Endpoints REST para crear y gestionar listas de reproducción N:M.
**Descripción detallada:**
- Qué pasó: El backend requiere exponer rutas para que un Frontend consulte las listas de un usuario y permita agregar/quitar IDs de canciones a una lista.
**Ubicación concreta:** [backend/app/controllers/listSongController.py](file:///home/eduartrob/Documentos/mantenimientoSoftware/bootcamp-mantenimiento-equipo-f/backend/app/controllers/listSongController.py)
**¿Exposición pública?:** No
**Urgencia / Prioridad:** Media
**Acciones inmediatas sugeridas:**
- [x] Crear ticket de seguimiento con plan de mitigación
**Acciones ya realizadas:** No
**Impacto estimado:** Experiencia de usuario.
**Persona o equipo responsable sugerido:** @SujeyCalderon
**Estimación de esfuerzo:** 2h
**Pasos siguientes recomendados:** Asegurar que las listas "isDefault" (Favoritos) no puedan ser borradas.
**Evidencia / enlaces / logs:** _No response_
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
**Persona o equipo responsable sugerido:** @SujeyCalderon
**Estimación de esfuerzo:** 1.5h
**Pasos siguientes recomendados:** Mockeos de controladores sin tocar base de datos.
**Evidencia / enlaces / logs:** _No response_
**¿Puedes ayudar con la solución?:**
- [x] Puedo colaborar escribiendo el fix / PR
**Notas adicionales:** _No response_

---

### [TASK] Pruebas Unitarias de Base de Datos PostgreSQL (10 tests)
**Categoría:** Tarea general / mejora
**Resumen:** Pruebas de comportamiento sobre operaciones ORM de SQLAlchemy.
**Descripción detallada:**
- Qué pasó: Necesitamos probar reglas estrictas de BD (cascadas OnDelete, creación autmática de Listas predeterminadas).
**Ubicación concreta:** `backend/tests/db/`
**¿Exposición pública?:** No
**Urgencia / Prioridad:** Media
**Acciones inmediatas sugeridas:**
- [x] Crear ticket de seguimiento con plan de mitigación
**Acciones ya realizadas:** No
**Impacto estimado:** Integridad de datos en Postgres.
**Persona o equipo responsable sugerido:** @SujeyCalderon
**Estimación de esfuerzo:** 1h
**Pasos siguientes recomendados:** Implementar fixtures limpias (setup/teardown de la DB en Pytest).
**Evidencia / enlaces / logs:** _No response_
**¿Puedes ayudar con la solución?:**
- [x] Puedo colaborar escribiendo el fix / PR
**Notas adicionales:** _No response_

---

### [TASK] Evolutivo: Soporte de Carátulas (Imágenes) para Canciones
**Categoría:** Tarea general / mejora
**Resumen:** Permitir subir archivo de imagen JPG/PNG junto con la canción original.
**Descripción detallada:**
- Qué pasó: Se requiere mejorar visualmente el Frontend enviándole una URL de carátula.
- Dónde: Tabla `song` y endpoint `POST /api/songs`
**Ubicación concreta:** [backend/app/models/songModel.py](file:///home/eduartrob/Documentos/mantenimientoSoftware/bootcamp-mantenimiento-equipo-f/backend/app/models/songModel.py)
**¿Exposición pública?:** No
**Urgencia / Prioridad:** Baja (Evolutivo)
**Acciones inmediatas sugeridas:**
- [x] Crear ticket de seguimiento con plan de mitigación
**Acciones ya realizadas:** No
**Impacto estimado:** Impacto positivo visual; requiere migración en BD (nuevo campo `imageFtpPath`).
**Persona o equipo responsable sugerido:** @SujeyCalderon
**Estimación de esfuerzo:** 1h
**Pasos siguientes recomendados:**
1. Crear modelo en SQLAlchemy.
**Evidencia / enlaces / logs:** _No response_
**¿Puedes ayudar con la solución?:**
- [x] Puedo colaborar escribiendo el fix / PR
**Notas adicionales:** _No response_

---

### [TASK] Desarrollo Core de Pruebas de Regresión Integradas
**Categoría:** Tarea general / mejora
**Resumen:** Redactar y desarrollar 10 pruebas de la suite de regresión con Pytest.
**Descripción detallada:**
- Qué pasó: Es imperativo garantizar que flujos básicos de BD y usuarios sigan funcionando pre/post despliegues.
**Ubicación concreta:** `backend/tests/regression/`
**¿Exposición pública?:** No
**Urgencia / Prioridad:** Alta
**Acciones inmediatas sugeridas:**
- [x] Crear ticket de seguimiento con plan de mitigación
**Acciones ya realizadas:** No
**Impacto estimado:** Malla de seguridad contra errores.
**Persona o equipo responsable sugerido:** @SujeyCalderon
**Estimación de esfuerzo:** 1.5h
**Pasos siguientes recomendados:** Integrar `pytest-flask` con casos de uso de Auth y Listas.
**Evidencia / enlaces / logs:** Relacionado a Issue #49.
**¿Puedes ayudar con la solución?:**
- [x] Puedo colaborar escribiendo el fix / PR
**Notas adicionales:** Trabajo compartido con Eduardo.
