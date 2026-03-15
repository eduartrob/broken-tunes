<a name="top"></a>
# CHANGELOG - BROKEN TUNES

**Versión actual:** v2.0.0

Este archivo registra cambios importantes del proyecto. Añade una entrada nueva arriba cada vez que completes un cambio relevante.

---

## ÍNDICE
- [Cómo usar este archivo](#como-usar-este-archivo)  
- [Versionamiento y reglas para cambiar versión](#versionamiento-y-reglas-para-cambiar-versi%C3%B3n)  
- [Historial de cambios](#historial-de-cambios)  
- [Plantilla para nuevas entradas](#plantilla-para-nuevas-entradas)  
- [Preguntas frecuentes (FAQ)](#preguntas-frecuentes-faq)  

---

## Cómo usar este archivo
1. Al terminar un cambio importante, añade una entrada nueva arriba en "Historial de cambios".
2. Sigue el formato de la plantilla (versión/fecha, tipo, breve detalle, archivos tocados, autor, issue).
3. Cuando el cambio requiera actualizar la versión, sigue las reglas en la sección "Versionamiento...".
4. No borres entradas antiguas; sólo añade nuevas.

---

## Versionamiento y reglas para cambiar versión

Usamos un esquema simple tipo SemVer: MAJOR.MINOR.PATCH (ej. 0.1.0).

- Bump PATCH (ej. 0.1.1) = Corrección de bugs o cambios pequeños que no añaden features.
- Bump MINOR (ej. 0.2.0) = Nueva funcionalidad que no rompe compatibilidad (feature visible, nuevos endpoints, UI importante).
- Bump MAJOR (ej. 1.0.0) = Cambio incompatible que rompe flujos existentes, reestructura DB o cambia contratos de API.

Reglas prácticas:
- Si el cambio es solo CSS o texto, solo añade entrada y no cambies versión (opcional: PATCH).
- Si agregas una nueva API o endpoint, sube MINOR.
- Si arreglas un bug visible o typo en lógica, sube PATCH.
- Si cambias la estructura de la base de datos o rompes endpoints, sube MAJOR.

Cómo cambiar la versión en el changelog:
- Edita la línea "Versión actual" al inicio con la nueva versión.
- Añade una entrada nueva con la versión y fecha en la parte superior del "Historial de cambios".

(Nota: el versionamiento en este archivo es manual; si usan git tags, pueden agregar tags aparte.)

---

## Historial de cambios

### [Unreleased] - En desarrollo

> **📝 INSTRUCCIONES PARA EL EQUIPO:**

#### Task #50 - Pruebas Unitarias/Integración de Sistema FTP
- **Tipo:** Agregado
- **Detalle:** Implementación de una suite de 10 pruebas unitarias para `FtpService` utilizando `pytest` y mocks de `ftplib`. Se validaron flujos de conexión, creación de directorios recursivos, subida de bytes y file-likes, borrado resiliente y descarga de archivos.
- **Archivos tocados:** `backend/tests/ftp/test_ftp_service.py`, `backend/tests/ftp/__init__.py`
- **Autor:** eduartrob
- **Issue:** #50


#### Task #49 - Framework de Pruebas de Regresión Integradas
- **Tipo:** Agregado
- **Detalle:** Desarrollo del armazón base para pruebas de regresión automáticas en el backend usando Pytest y SQLite en memoria (`sqlite:///:memory:`). Creación de fixtures globales en `conftest.py` y mitigación de problemas de ruta de paquetes para garantizar la integridad de la base MVC y del comportamiento de listado de canciones.
- **Archivos tocados:** `backend/tests/conftest.py`, `backend/tests/regression/test_base.py`, `backend/pytest.ini`, `backend/requirements.txt`, refactorización de imports en archivos de la app.
- **Autor:** eduartrob / sujey
- **Issue:** #49

#### Implementar Healthchecks para Contenedores Docker
- **Tipo:** Mejora
- **Detalle:** Se añadieron bloques `healthcheck` a los servicios de Flask, Postgres y FTP en todos los archivos `docker-compose*.yml` (`pg_isready` para DB, `nc` para FTP y `curl /api/health` para Flask) asegurando mayor fiabilidad y que no fallen en cascada.
- **Archivos tocados:** `docker-compose.yml`, `docker-compose.staging.yml`, `docker-compose.prod.yml`, `backend/docker-compose.yml`
- **Autor:** eduartrob
- **Issue:** N/A
> Agrega tu task aquí abajo siguiendo el formato. NO cambies el archivo `VERSION` todavía.
> Cuando hagamos release, esta sección se convertirá en la próxima versión y actualizaremos `VERSION`.

#### Task #65 - Controladores de Listas de Reproducción
- **Tipo:** Agregado
- **Detalle:** Implementación de controladores y rutas REST para la gestión de listas de reproducción con relación Muchos a Muchos (N:M). Soporta creación, eliminación (protegiendo listas default), consulta de detalles de lista y gestión de canciones (añadir/quitar) filtrado por usuario autenticado (JWT).
- **Archivos tocados:** `backend/app/controllers/listSongController.py`, `backend/app/routes/listSongRoutes.py`, `backend/app/__init__.py`, `backend/app/models/listSongModel.py`
- **Autor:** sujey
- **Issue:** #65

#### Task #69 - Suite de Pruebas de Regresión Integradas
- **Tipo:** Agregado / Refactorizado
- **Detalle:** Desarrollo de 10 pruebas de regresión con Pytest cubriendo flujos de Autenticación, Usuarios y Listas de Reproducción (N:M). Refactorización del AuthController para mejorar la integración con SQLAlchemy y manejo de errores de concurrencia/duplicados.
- **Archivos tocados:** `backend/tests/regression/test_regression_suite.py`, `backend/app/controllers/authController.py`, `CHANGELOG.md`
- **Autor:** sujey
- **Issue:** #69

#### Task #66 - Pruebas Unitarias de Backend HTTP Flask
- **Tipo:** Agregado
- **Detalle:** Implementación de 10 pruebas unitarias para handlers HTTP de Flask. Validación de manejo de JSON malformado, seguridad de tokens JWT (inexistentes/inválidos/expirados) y verificación de códigos de estado HTTP (200, 400, 401, 422) mediante el uso de mocks para controladores.
- **Archivos tocados:** `backend/tests/api/test_api_handlers.py`
- **Autor:** sujey
- **Issue:** #66

#### Task #67 - Pruebas Unitarias de Base de Datos PostgreSQL
- **Tipo:** Agregado
- **Detalle:** Implementación de 10 pruebas unitarias sobre los modelos de SQLAlchemy. Validación de restricciones de tabla (`UNIQUE`, `NULL`), integridad referencial mediante eliminaciones en cascada (`OnDelete CASCADE`) y lógica de negocio a nivel de modelo (creación automática de listas predeterminadas).
- **Archivos tocados:** `backend/tests/db/test_models_logic.py`
- **Autor:** sujey
- **Issue:** #67

#### Configurar entornos Docker (Dev, Staging, Prod)
- **Tipo:** Agregado
- **Detalle:** Docker Compose con 3 entornos (dev, staging, prod): Flask, PostgreSQL y vsftpd. Archivos docker-compose.yml, docker-compose.staging.yml, docker-compose.prod.yml y .env.example.
- **Archivos tocados:** `docker-compose*.yml`, `.env.example`, `backend/Dockerfile`, `backend/requirements.txt`
- **Autor:** Sujey Calderón
- **Issue:** N/A (realizado antes del backlog)

#### Configurar CORS del Backend para el Frontend
- **Tipo:** Agregado
- **Detalle:** Integración de Flask-CORS para permitir peticiones desde el frontend en distintos hosts/puertos (OPTIONS preflight). Orígenes configurables por .env (CORS_ORIGINS) en dev/staging/prod.
- **Archivos tocados:** `backend/app/__init__.py`, `backend/config.py`, `backend/requirements.txt`, `.env.example`
- **Autor:** eduartrob
- **Issue:** #75

#### Eliminar scripts de utilidad ajenos al proyecto
- **Tipo:** Eliminado
- **Detalle:** Eliminación de md_to_docx.py y convert.py (scripts personales de conversión/exportación, no parte de la rockola). Añadidos a .gitignore.
- **Archivos tocados:** `md_to_docx.py`, `convert.py`, `.gitignore`
- **Autor:** eduartrob
- **Issue:** N/A

#### Controladores y CRUD de Canciones + FTP
- **Tipo:** Agregado
- **Detalle:** Lógica completa para CRUD de canciones: recepción de MP3 por POST, subida al servidor FTP (vsftpd) vía red Docker, guardado de metadatos y ruta en PostgreSQL. Endpoints: GET /api/songs (listar), POST /api/songs (subir con validación estricta de extensión .mp3), DELETE /api/songs/:id (borrar en BD y FTP), GET /api/songs/:id/play (stream del audio).
- **Archivos tocados:** `backend/app/controllers/songController.py`, `backend/app/routes/songRoutes.py`, `backend/app/services/ftpService.py` (nuevo)
- **Autor:** eduartrob
- **Issue:** #48 (relacionado)

### [v2.0.0] - 2026-02-26 - Rediseño Arquitectura MVC y PostgreSQL

#### Task #42 - Rediseño ER, PostgreSQL y Estructura MVC
- **Tipo:** Cambiado / Agregado
- **Detalle:** Reestructuración mayor a arquitectura MVC (models, controllers, routes). Cambio a BD PostgreSQL, manejo de MP3 por FTP local (vsftpd) en Docker, y documentación del nuevo modelo de datos para autenticación y listas de canciones.
- **Archivos tocados:** `DIAGRAMA_ER.md`, `backend/`, `frontend/README.md`
- **Autor:** eduartrob
- **Issue:** #42

#### Task #43 - Limpiar el backend de los archivos obsoletos
- **Tipo:** Eliminado
- **Detalle:** Reorganización del proyecto para eliminar archivos legacy y obsoletos del sistema anterior radicados en la raíz. Se eliminaron `app.py`, `server_old.py`, `upload_to_db.py` e `index.html`. Limpieza de directorios temporales y verificación de reglas de exclusión en `.gitignore` para mantener el orden y la limpieza del repositorio.
- **Archivos tocados:** `app.py`, `server_old.py`, `upload_to_db.py`, `index.html`, `.gitignore`
- **Autor:** sujey
- **Issue:** #43

#### Task #44 - Crear modelos camelCase para songs y backups
- **Tipo:** Agregado
- **Detalle:** Creación de modelos de datos (`songModel.py` y `backupModel.py`) bajo la convención camelCase. Implementación de métodos CRUD para la gestión de canciones (`getSongs`, `getSongById`, `createSong`, `deleteSong`) y un sistema de respaldos (`createBackup`, `restoreBackup`, `deleteBackup`) para asegurar la integridad de la información.
- **Archivos tocados:** `backend/app/models/songModel.py`, `backend/app/models/backupModel.py`, `backend/app/models/__init__.py`
- **Autor:** sujey
- **Issue:** #44

#### Task #64 - Controladores y Rutas de Autenticación (Auth)
- **Tipo:** Agregado
- **Detalle:** Implementación de la capa lógica de autenticación mediante el desarrollo de controladores y rutas protegidas con JWT y cifrado bcrypt. Inclusión de hashing de contraseñas, generación de tokens JWT, y creación automática de listas "Todas las canciones" y "Favoritas" al registrarse satisfactoriamente. Configuración de variables de entorno para seguridad de tokens.
- **Archivos tocados:** `backend/requirements.txt`, `backend/config.py`, `backend/app/models/userModel.py`, `backend/app/models/listSongModel.py`, `backend/app/controllers/authController.py`, `backend/app/routes/authRoutes.py`, `backend/app/__init__.py`
- **Autor:** sujey
- **Issue:** #64

#### Task #45 - Configurar Docker con 3 entornos
- **Tipo:** Agregado
- **Detalle:** Creación de configuración multi-entorno (dev, staging, prod) mediante archivos `docker-compose.yml`, `docker-compose.staging.yml` y `docker-compose.prod.yml`. Implementación de nuevo stack tecnológico: Backend Flask, Base de Datos PostgreSQL (reemplazando MySQL), almacenamiento FTP (vsftpd) y Nginx como proxy inverso para producción. Actualización de `.env.example` con variables de entorno específicas para DB, FTP y Flask.
- **Archivos tocados:** `docker-compose.yml`, `docker-compose.staging.yml`, `docker-compose.prod.yml`, `.env.example`, `backend/config.py`
- **Autor:** sujey
- **Issue:** #45

#### Task #65 - Controladores de Listas de Reproducción
- **Tipo:** Agregado
- **Detalle:** Implementación de controladores y rutas REST para la gestión de listas de reproducción con relación Muchos a Muchos (N:M). Soporta creación, eliminación (protegiendo listas default), consulta de detalles de lista y gestión de canciones (añadir/quitar) filtrado por usuario autenticado (JWT).
- **Archivos tocados:** `backend/app/controllers/listSongController.py`, `backend/app/routes/listSongRoutes.py`, `backend/app/__init__.py`, `backend/app/models/listSongModel.py`
- **Autor:** sujey
- **Issue:** #65

#### Task #06 - Sistema de versionado semántico
- **Tipo:** Agregado
- **Detalle:** Implementación de sistema de versionado semántico (SemVer). Creación de archivo `requirements.txt` con dependencias Python. Creación de archivo `VERSION` con versión actual. Nuevo endpoint `GET /api/version` para consultar versión. Documentación de versionado en README.
- **Archivos tocados:** `requirements.txt`, `VERSION`, `app.py`, `CHANGELOG.md`, `README.md`
- **Autor:** palomeque
- **Issue:** #6

#### Task #07 - Credenciales vulnerables
- **Tipo:** Arreglado
- **Detalle:** Remediación de credenciales hardcodeadas expuestas públicamente. Eliminación de contraseñas en texto plano del código fuente. Creación de `.gitignore` para prevenir commits de archivos sensibles. Creación de `.env.example` para documentar variables de entorno requeridas. Actualización de login en frontend para validar contra servidor en lugar de JavaScript local.
- **Archivos tocados:** `.env`, `index.html`, `backup_db.sql`, `.gitignore`, `.env.example`
- **Autor:** sujey
- **Issue:** #07

#### Task #23 - Documentación de entorno virtual
- **Tipo:** Agregado
- **Detalle:** Actualización del README con instrucciones para crear y activar entorno virtual (venv). Documentación del error "externally-managed-environment" en sistemas Linux modernos. Añadir dependencia `dotenv` al requirements.txt. Resolución de conflictos de merge con dev.
- **Archivos tocados:** `README.md`, `requirements.txt`, `app.py`
- **Autor:** palomeque
- **Issue:** #23


#### Task #08 - Inconsistencia API/Frontend en login
- **Tipo:** Verificado
- **Detalle:** Se verificó que el issue "Login del frontend no usa el backend real" ya fue corregido. La función `doLogin()` en index.html ahora llama a `/login` via fetch y el backend retorna `role` correctamente. El login funciona con las credenciales definidas en `.env`.
- **Archivos tocados:** Verificación de `index.html`, `app.py`
- **Autor:** palomeque
- **Issue:** #8

#### Task #09 - [x] Crear ticket de seguimiento con plan de mitigación
**Acciones ya realizadas:** Sí
**Impacto estimado:** Prevención de archivos huérfanos y saturación de E/S.
**Persona o equipo responsable sugerido:** @eduartrob
**Estimación de esfuerzo:** 1.5h
**Pasos siguientes recomendados:** Integrar con el suite de regresión general.

#### Task #50 - Pruebas Unitarias/Integración de Sistema FTP
- **Tipo:** Agregado
- **Detalle:** Implementación de una suite de 10 pruebas unitarias para `FtpService` utilizando `pytest` y mocks de `ftplib`. Se validaron flujos de conexión, creación de directorios recursivos, subida de bytes y file-likes, borrado resiliente y descarga de archivos.
- **Archivos tocados:** `backend/tests/ftp/test_ftp_service.py`, `backend/tests/ftp/__init__.py`
- **Autor:** eduartrob
- **Issue:** #50

#### Task #09 - Falta de debug claro
- **Tipo:** Arreglado
- **Detalle:** Verificación de que el modo debug está controlado por variable de entorno (`FLASK_DEBUG`). El debug está deshabilitado por defecto (`False`) para prevenir exposición de stack traces y ejecución de código en producción. Configuración segura aplicada en `app.py`.
- **Archivos tocados:** `app.py`, `.env`
- **Autor:** sujey
- **Issue:** #09


#### Task #14 - SQL Injection en rutas /play
- **Tipo:** Verificado/Arreglado
- **Detalle:** Se verificó que la vulnerabilidad de SQL Injection en la ruta `/play/<id>` ya está corregida. Se usa query parametrizada (`%s`) en lugar de concatenación directa. Esto previene ataques de inyección SQL que podrían comprometer la base de datos.  
- **Archivos tocados:** Verificación de `app.py` (línea 170)
- **Autor:** palomeque
- **Issue:** #14

#### Task #12 - Eliminación de Login
- **Tipo:** Eliminado
- **Detalle:** Eliminación completa del sistema de autenticación para acceso libre. Se eliminó la ruta `/login` del servidor y el formulario de inicio de sesión de la interfaz. Los backups se registran ahora bajo el usuario predeterminado 'web_user'.
- **Archivos tocados:** `app.py`, `index.html`
- **Autor:** sujey
- **Issue:** #12

### [v2.0.0] - 2026-02-26 - Rediseño Arquitectura MVC y PostgreSQL

#### Task #42 - Rediseño ER, PostgreSQL y Estructura MVC
- **Tipo:** Cambiado / Agregado
- **Detalle:** Reestructuración mayor a arquitectura MVC (models, controllers, routes). Cambio a BD PostgreSQL, manejo de MP3 por FTP local (vsftpd) en Docker, y documentación del nuevo modelo de datos para autenticación y listas de canciones.
- **Archivos tocados:** `DIAGRAMA_ER.md`, `backend/`, `frontend/README.md`
- **Autor:** eduartrob
- **Issue:** #42

#### Task #43 - Limpiar el backend de archivos obsoletos
- **Tipo:** Eliminado
- **Detalle:** Limpieza exhaustiva del directorio raíz eliminando archivos obsoletos (app.py, server_old.py, upload_to_db.py, index.html) y la carpeta uploads/, migrando la lógica a la nueva estructura MVC.
- **Archivos tocados:** `app.py`, `server_old.py`, `upload_to_db.py`, `index.html`, `uploads/`
- **Autor:** eduartrob / sujey
- **Issue:** #43

#### Task #46 - Modelos PostgreSQL con SQLAlchemy y Alembic
- **Tipo:** Agregado
- **Detalle:** Creación de modelos de base de datos usando convención camelCase (userModel, songModel, listSongModel) con SQLAlchemy para PostgreSQL. Configuración de migraciones automáticas con Alembic.
- **Archivos tocados:** `backend/app/models/`, `backend/migrations/`
- **Autor:** eduartrob
- **Issue:** #46

#### Task #50 - Release versión 2.0.0 y actualización de Changelog
- **Tipo:** Documentación
- **Detalle:** Actualización de la versión del proyecto a la 2.0.0. Limpieza profunda del CHANGELOG.md para eliminar el historial de la versión 1.x obsoleta y reflejar únicamente los cambios de la nueva arquitectura MVC.
- **Archivos tocados:** `VERSION`, `CHANGELOG.md`
- **Autor:** eduartrob
- **Issue:** #50

(Agrega nuevas entradas aquí arriba cada vez que hagas cambios.)

---

## Plantilla para nuevas entradas

Pega esto arriba cuando termines un cambio. Rellena `ISSUE_LINK` con la URL del issue/task que motivó el cambio (si no existe, poner `N/A`).

```
### [vX.Y.Z] - AAAA-MM-DD - Título corto
- **Tipo:** Agregado/Cambiado/Arreglado/Eliminado
- **Detalle:** Una frase clara de qué se hizo.
- **Archivos tocados:** archivo1, archivo2
- **Autor:** rol o iniciales (ej. Frontend, Backend, Docs)
- **Issue:** ISSUE_LINK
```

Notas sobre el campo Issue:
- Use un enlace a la issue en el tracker del proyecto (ej. `https://github.com/owner/repo/issues/123`) o al ticket en la herramienta que usen.
- Si no hubo un issue formal, poner `N/A` o un link a la discusión relevante.

---

## Preguntas frecuentes (FAQ)

- ¿Quién anota el changelog?  
  Quien haga el cambio (o la persona que mergea el PR). Si fueron varios, pongan los roles o iniciales.

- ¿Cada commit necesita entrada?  
  No. Solo cambios relevantes: features, fixes, cambios en DB, etc.

- ¿Dónde actualizo la versión?  
  Edita "Versión actual" arriba y usa la plantilla para añadir la entrada. Sigue las reglas de versionamiento.

- ¿Qué hago si olvidé anotar algo?  
  Añádelo cuando recuerdes; mejor tarde que nunca.

- ¿Puedo borrar o reescribir entradas?  
  No, mantenlo como historial completo.

- ¿Necesito pruebas o CI para anotar?  
  No obligatorio. Si tienes CI/PR, añade la referencia (opcional).

[Ir al principio](#top)

---

## Pequeños consejos prácticos
- Mantén frases cortas y concretas.
- Sé consistente en los tipos (Agregado/Cambiado/Arreglado/Eliminado).
- Añadir el rol o nombre del autor y el enlace al issue ayuda a rastrear decisiones.

---

Si quieres, puedo:
- Añadir un pequeño script opcional que ponga la plantilla nueva arriba (solo crea la plantilla, no rellena campos), o
- Generar un ejemplo de entrada con un issue real ficticio para que el equipo vea cómo queda. ¿Cuál prefieres?