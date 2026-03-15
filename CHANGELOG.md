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
> Agrega tu task aquí abajo siguiendo el formato. NO cambies el archivo `VERSION` todavía.
> Cuando hagamos release, esta sección se convertirá en la próxima versión y actualizaremos `VERSION`.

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