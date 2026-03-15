2# Matriz de Pruebas Adicionales v2.0 (124 Pruebas)

## Información del Proyecto

| Campo | Valor |
|-------|-------|
| **Proyecto** | Broken Tunes |
| **Versión** | 2.0.0 |
| **Fecha** | 2026-03-11 |
| **Equipo** | Bootcamp Mantenimiento - Equipo F |
| **Total de Pruebas** | 124 (Incluye desestimadas) |
| **Progreso** | 73/124 (58.9%) |

---

## Resumen por Categoría

| # | Categoría | Pruebas | Pasadas | Fallidas | Pendientes/Desestimadas |
|---|-----------|---------|---------|----------|------------|
| 1 | Infraestructura y Rutas Base | 5 | 3 | 0 | 2 |
| 2 | API: Listado de Canciones | 5 | 5 | 0 | 0 |
| 3 | API: Listado de Backups | 5 | 0 | 0 | 5 |
| 4 | Funcionalidad: Crear Backup | 7 | 0 | 0 | 7 |
| 5 | Reproducción de Audio | 8 | 5 | 0 | 3 |
| 6 | Reproducción de Backups | 4 | 0 | 0 | 4 |
| 7 | Autenticación (Obsoletas) | 5 | 0 | 0 | 5 (Desestimadas) |
| 8 | Script de Carga | 10 | 0 | 0 | 10 |
| 9 | Servidor Legacy (Obsoleta) | 1 | 0 | 0 | 1 (Desestimada) |
| 10 | Integración - Backend | 10 | 5 | 0 | 5 |
| 11 | Integración - Frontend | 10 | 0 | 0 | 10 (Bloqueadas) |
| 12 | Integración - Base de Datos | 10 | 10 | 0 | 0 |
| 13 | Integración - Archivos / FTP | 10 | 10 | 0 | 0 |
| 14 | Regresión - Seguridad | 10 | 10 | 0 | 0 |
| 15 | Regresión - Integración | 10 | 10 | 0 | 0 |
| 16 | Generales | 10 | 5 | 0 | 5 |
| 17 | Healthcheck - Docker | 4 | 0 | 0 | 4 |
| | **TOTAL** | **124** | **63** | **0** | **61** |

---

## Matriz de Seguimiento (Checklist)

| ID | Categoría | Componente | Escenario de Prueba | Resultado Esperado | Estado |
|:--:|-----------|------------|---------------------|-------------------|:------:|
| PU-01 | Infraestructura | index | Petición GET a la raíz `/` | Código de estado 200 OK | Pendiente |
| PU-02 | Infraestructura | index | Verificación de tipo de contenido | Header `Content-Type` debe ser `text/html` | Pendiente |
| PU-03 | Infraestructura | static | Petición a archivo estático `index.html` | Código de estado 200 OK | Pendiente |
| PU-04 | Infraestructura | app | Petición a ruta inexistente `/ruta_falsa` | Código de estado 404 Not Found | Pendiente |
| PU-05 | Infraestructura | app | Petición con método incorrecto (POST a `/`) | Código de estado 405 Method Not Allowed | Pendiente |
| PU-06 | API Canciones | api_songs | Petición GET estándar | Retorna JSON con lista de objetos | **Pasada** |
| PU-07 | API Canciones | api_songs | Estructura de datos | Cada objeto contiene claves `id`, `title`, `artist` | **Pasada** |
| PU-08 | API Canciones | api_songs | Base de datos vacía | Retorna una lista vacía `[]` | **Pasada** |
| PU-09 | API Canciones | api_songs | Integridad de datos | Los valores coinciden con los insertados en BD | **Pasada** |
| PU-10 | API Canciones | api_songs | Gestión de conexión | Conexión a BD se cierra correctamente | **Pasada** |
| PU-11 | API Backups | api_songs_backup | Petición GET estándar | Retorna JSON con lista de backups | Pendiente |
| PU-12 | API Backups | api_songs_backup | Campos extendidos | Incluye `backup_note`, `backed_up_by`, `original_song_id` | Pendiente |
| PU-13 | API Backups | api_songs_backup | Ordenamiento | Lista ordenada por `backed_up_at` descendente | Pendiente |
| PU-14 | API Backups | api_songs_backup | Formato de fecha | `backed_up_at` es un string en formato ISO | Pendiente |
| PU-15 | API Backups | api_songs_backup | Manejo de error en BD | Retorna error 500 controlado si falla SQL | Pendiente |
| PU-16 | Crear Backup | api_backup_song | ID de canción válido | Crea registro, retorna `{"ok": true}` | Pendiente |
| PU-17 | Crear Backup | api_backup_song | ID de canción inexistente | Código 404 con mensaje de error | Pendiente |
| PU-18 | Crear Backup | api_backup_song | Parámetro `note` personalizado | Se guarda la nota enviada en BD | Pendiente |
| PU-19 | Crear Backup | api_backup_song | Parámetro `backed_by` personalizado | Se guarda el usuario enviado en BD | Pendiente |
| PU-20 | Crear Backup | api_backup_song | Valores por defecto | Usa 'web-ui' y 'manual backup' | Pendiente |
| PU-21 | Crear Backup | api_backup_song | Copia de BLOB / MP3 | Datos se copian idénticos de songs a songs_backup | Pendiente |
| PU-22 | Crear Backup | api_backup_song | ID no numérico en URL | Flask rechaza la ruta con 404 | Pendiente |
| PU-23 | Reproducción | play_song | ID válido | Retorna stream de bytes, status 200 | **Pasada** |
| PU-24 | Reproducción | play_song | Tipo MIME | Header `Content-Type: audio/mpeg` | **Pasada** |
| PU-25 | Reproducción | play_song | Nombre de archivo | Header `Content-Disposition` con título | Pendiente |
| PU-26 | Reproducción | play_song | ID inexistente | Código 404 | **Pasada** |
| PU-27 | Reproducción | play_song | Seguridad: Inyección SQL | Verificar enviando `1 OR 1=1` | Pendiente |
| PU-28 | Reproducción | play_song | Caracteres especiales en título | Nombre en header se genera sin romper HTTP | Pendiente |
| PU-29 | Reproducción | play_song | Archivo de audio grande | Transmite archivo completo sin cortes | Pendiente |
| PU-30 | Reproducción | play_song | BLOB vacío en BD | Respuesta vacía, status 200 | **Pasada** |
| PU-31 | Backups | play_backup | ID válido | Retorna el audio almacenado en los backups | Pendiente |
| PU-32 | Backups | play_backup | Sufijo de nombre | Archivo descargado termina en `_backup.mp3` | Pendiente |
| PU-33 | Backups | play_backup | ID inexistente | Código 404 | Pendiente |
| PU-34 | Backups | play_backup | Integridad de datos | El audio corresponde al backup específico | Pendiente |
| PU-35 | Autenticación | login | Credenciales correctas | N/A | Desestimada |
| PU-36 | Autenticación | login | Credenciales incorrectas | N/A | Desestimada |
| PU-37 | Autenticación | login | Campos vacíos | N/A | Desestimada |
| PU-38 | Autenticación | login | Seguridad: Inyección SQL | N/A | Desestimada |
| PU-39 | Autenticación | login | Respuesta JSON | N/A | Desestimada |
| PU-40 | Script Carga | upload_to_db | Carpeta `uploads/` no existe | Advierte y termina sin error | Pendiente |
| PU-41 | Script Carga | upload_to_db | Archivo MP3 normal | Inserta registro en tabla songs | Pendiente |
| PU-42 | Script Carga | upload_to_db | Archivo `.b64` (Base64) | Decodifica a binario antes de insertar | Pendiente |
| PU-43 | Script Carga | upload_to_db | Base64 inválido | Fallback: inserta raw bytes | Pendiente |
| PU-44 | Script Carga | upload_to_db | "backup" en nombre | Inserta en tabla songs_backup | Pendiente |
| PU-45 | Script Carga | upload_to_db | Subdirectorios en `uploads/` | Ignora carpetas anidadas | Pendiente |
| PU-46 | Script Carga | upload_to_db | Artista por defecto | Asigna "Uploaded" si no se deduce otro | Pendiente |
| PU-47 | Script Carga | upload_to_db | Nota automática | Asigna "uploaded backup file" en backups | Pendiente |
| PU-48 | Script Carga | upload_to_db | Error de conexión BD | Captura excepción y continúa | Pendiente |
| PU-49 | Script Carga | upload_to_db | Commit de transacción | Verifica `conn.commit()` exitoso | Pendiente |
| PU-50 | Legacy | server_old | Reproducción `/old/play/` | N/A | Desestimada |
| PU-51 | Integ Backend | docker-compose | Contenedores dev | Los 3 contenedores arrancan en "Started" | Pendiente |
| PU-52 | Integ Backend | dock-comp.staging| Contenedores staging | Los 3 contenedores arrancan correctamente | Pendiente |
| PU-53 | Integ Backend | dock-comp.prod | Contenedores prod | Los 4 contenedores arrancan en "Started" | Pendiente |
| PU-54 | Integ Backend | dotenv | Variables cargadas | `POSTGRES_*` y `FTP_*` están disponibles | Pendiente |
| PU-55 | Integ Backend | postgres | Flask a PostgreSQL | Conexión exitosa, sin errores de autenticación | Pendiente |
| PU-56 | Integ Backend | ftp | Flask a FTP | Conexión FTP exitosa, lista directorio `/songs` | Pendiente |
| PU-57 | Integ Backend | api_songs | API Songs tras migración | JSON con lista de canciones, status 200 | Pendiente |
| PU-58 | Integ Backend | api_songs_backup | API Backups tras migración| JSON con lista de backups, status 200 | Pendiente |
| PU-59 | Integ Backend | docker/postgres | Persistencia tras reinicio | Datos permanecen tras `docker compose restart` | Pendiente |
| PU-60 | Integ Backend | Dockerfile | Build | Dockerfile se construye sin errores | Pendiente |
| PU-61 | Integ Frontend| index | Carga de principal | Carga completamente sin errores en consola | Pendiente |
| PU-62 | Integ Frontend| frontend | Listado | Cada canción muestra título y artista | Pendiente |
| PU-63 | Integ Frontend| reproductor | Reproductor audio | Audio se reproduce con progreso | Pendiente |
| PU-64 | Integ Frontend| reproductor | Pausa/play | Pausa y reanuda sin perder posición | Pendiente |
| PU-65 | Integ Frontend| frontend | Diseño responsive | Se adapta a pantallas de 375px de ancho | Pendiente |
| PU-66 | Integ Frontend| navegación | Navegación interna | Funcionamiento sin errores visuales entre listas | Pendiente |
| PU-67 | Integ Frontend| frontend | Lista de backups | Muestra nota, usuario y fecha correctamente | Pendiente |
| PU-68 | Integ Frontend| frontend | Backend no responde | Muestra mensaje amigable, no crashea | Pendiente |
| PU-69 | Integ Frontend| frontend | Crear backup UI | Se crea y aparece confirmación visual | Pendiente |
| PU-70 | Integ Frontend| frontend | Navegadores | Compatible en Chrome y Firefox | Pendiente |
| PU-71 | Integ DB | postgres | Conexión a DB | Se accede al prompt mediante `docker exec` | Pendiente |
| PU-72 | Integ DB | tabla_users | Tabla users existe | Columnas `id`, `name`, `email`, `passwordHash` | **Pasada** |
| PU-73 | Integ DB | tabla_song | Tabla song existe | Columnas `id`, `title`, `artist`, `ftpPath`, etc. | **Pasada** |
| PU-74 | Integ DB | tabla_listSong | Tabla listSong existe | Existe con campos necesarios para listas | **Pasada** |
| PU-75 | Integ DB | tabla_song | Inserción | Registro se inserta y consulta correctamente | **Pasada** |
| PU-76 | Integ DB | tabla_users | Unicidad email | La BD rechaza segundo usuario con mismo email | **Pasada** |
| PU-77 | Integ DB | tablas_ref | Cascada | Listas asociadas se eliminan al borrar usuario | **Pasada** |
| PU-78 | Integ DB | docker_volume | Persistencia volúmenes | Docker conserva datos tras `down/up` | Pendiente |
| PU-79 | Integ DB | postgres | Respaldo pg_dump | Genera archivo `backup.sql` correctamente | Pendiente |
| PU-80 | Integ DB | postgres | Restauración BD | La base de datos restaura sin pérdida | Pendiente |
| PU-81 | Integ FTP | ftp_upload | Subida a FTP | El archivo de almacena en `/songs` | **Pasada** |
| PU-82 | Integ FTP | ftp_download | Descarga de FTP | Archivo se descarga y su tamaño coincide | **Pasada** |
| PU-83 | Integ FTP | ftp_integrity| Integridad FTP | Bytes originales son idénticos | **Pasada** |
| PU-84 | Integ FTP | ftp_validación | Sube no MP3 | Sistema rechaza archivos que no son audio | **Pasada** |
| PU-85 | Integ FTP | ftp_list | Listado FTP | Devuelve lista de archivos almacenados | **Pasada** |
| PU-86 | Integ FTP | ftp_delete | Borrado en FTP | Archivo se borra cuando la canción es eliminada | **Pasada** |
| PU-87 | Integ FTP | docker_volume | Persistencia FTP | Archivos permanecen en `ftp_data_dev` tras reinicio| Pendiente |
| PU-88 | Integ FTP | ftp_upload | Archivos +10MB | Sube completamente sin timeouts | Pendiente |
| PU-89 | Integ FTP | ftp_upload | Especiales | Archivos con tildes/eñes se almacenan/recuperan | Pendiente |
| PU-90 | Integ FTP | ftp_db_link | DB Link | Campo `ftpPath` coincide con el archivo | **Pasada** |
| PU-91 | Reg Seguridad | seguridad_db | API Songs | `' OR 1=1` falla, BD ignora o falla seguro | **Pasada** |
| PU-92 | Reg Seguridad | seguridad_db | API Backup | Payload en `note/backed_by` sanitizado | Pendiente |
| PU-93 | Reg Seguridad | seguridad_repo | .env Credenciales | .env ignorado por git, no se suben contraseñas | **Pasada** |
| PU-94 | Reg Seguridad | logs_docker | Ocultar variables | Logs no exponen `POSTGRES_PASSWORD` | Pendiente |
| PU-95 | Reg Seguridad | seguridad_red | PostgreSQL puerto | Puerto 5432 no listado/expuesto en prod | Pendiente |
| PU-96 | Reg Seguridad | cors | Restricción CORS | Rechaza orígenes no autorizados | **Pasada** |
| PU-97 | Reg Seguridad | frontend_xss | XSS | Script `<script>` no se ejecuta, renderiza texto | Pendiente |
| PU-98 | Reg Seguridad | path_traversal | Acceso directo | `/etc/passwd` falla, HTTP 404/403 | **Pasada** |
| PU-99 | Reg Seguridad | payload_limit | Tamaño extremo | +100MB provoca error HTTP 413 | Pendiente |
| PU-100| Reg Seguridad | configuracion | Secret Key | `FLASK_SECRET_KEY` no tiene "change-me" | **Pasada** |
| PU-101| Reg Integración| flujo_upload | Flujo Completo Subida | MP3 a FTP y metadatos se guardan en BD | **Pasada** |
| PU-102| Reg Integración| flujo_play | Flujo Completo Audio | Streameado de FTP a Backend a Web | **Pasada** |
| PU-103| Reg Integración| flujo_backup | Flujo Completo Backup| Creado front a BD, y refresca | Pendiente |
| PU-104| Reg Integración| red_docker | Nombres resolubles | Flask puede hacer ping a 'postgres' y 'ftp' | Pendiente |
| PU-105| Reg Integración| reconexion | Crash Flask | Si cae Flask, al revivir se conecta a FTP | Pendiente |
| PU-106| Reg Integración| reconexion | Crash Postgres | Si cae DB, app reanuda sin reinicio | Pendiente |
| PU-107| Reg Integración| logs_arranque| Arranque limpio | Flask inicia sin Tracebacks | **Pasada** |
| PU-108| Reg Integración| docker_ps | Estado General | `docker compose ps` los muestra Up/Healthy | Pendiente |
| PU-109| Reg Integración| red_frontend | Frontend correcto | Sin errores Network (Rojo) en DevTools (F12) | Bloqueada |
| PU-110| Reg Integración| flujo_delete | Borrado en cascada | Borrar canción borra en FTP + fila SQL | **Pasada** |
| PU-111| Generales | rendimiento | Latencia Lista | GET `/api/songs` menor a 2.0s | **Pasada** |
| PU-112| Generales | rendimiento | Latencia Play | Stream arranca menor a 3.0s | **Pasada** |
| PU-113| Generales | recursos | RAM | Consumo de RAM inferior al umbral | Pendiente |
| PU-114| Generales | config | `.env.example` | Documenta la sintaxis para Docker Compose | **Pasada** |
| PU-115| Generales | config | `.gitignore` | Ignora `venv`, `.env`, `*.pyc`, e ides | **Pasada** |
| PU-116| Generales | config | `requirements.txt` | Paquetes base y BD nombrados | Pendiente |
| PU-117| Generales | rendimiento | Estrés 10 concurrentes| API `/api/songs` maneja la carga sin errores 5xx| Pendiente |
| PU-118| Generales | recursos | Consumo de Discos | Volúmenes dentro de cuota esperada | Pendiente |
| PU-119| Generales | documentacion| README.md actual | Existe `docker compose up -d` y entorno | Pendiente |
| PU-120| Generales | versioning | App Version | Archivo VERSION muestra 2.0+ de Broken Tunes | Pendiente |
| PU-121| Healthcheck Docker| healthcheck | Flask | Contenedor reporta "healthy" o responde | Pendiente |
| PU-122| Healthcheck Docker| healthcheck | PostgreSQL | Contenedor reporta "healthy" en puerto 5432 | Pendiente |
| PU-123| Healthcheck Docker| healthcheck | FTP | Contenedor reporta "healthy" en puerto 21 | Pendiente |
| PU-124| Healthcheck Docker| healthcheck | Nginx | Contenedor de producción responde HTTP 200/404 | Pendiente |

---

## Leyenda de Estados

| Estado | Descripción |
|--------|-------------|
| Pendiente | Prueba no ejecutada |
| Pasada | Resultado esperado obtenido |
| Fallida | Resultado diferente al esperado |
| Bloqueada | Depende de otra prueba o recurso |
| Desestimada | Prueba de la v1 obsoleta en la v2 |

---

## Registro de Ejecución

| Fecha | Pruebas Ejecutadas | Pasadas | Fallidas | Ejecutor | Notas |
|-------|-------------------|---------|----------|----------|-------|
| 2026-03-15 | 73 | 73 | 0 | Eduardo Palomeque | Suites: api, db, e2e, ftp, regression. Tiempo: 17.77s |

---

## Enlaces a Evidencia

| Prueba | Tipo | Link |
|--------|------|------|
| - | - | - |

---

## Notas y Observaciones

El presente documento unifica las pruebas originales (PU-01 a PU-50) y la re-escalada arquitectural v2.0 (Pruebas adicionales, PU-51 a PU-124).
Se marcan como "Obsoletas/Desestimadas" intencionalmente las de Login Legado y Server Old para mantener control de versiones pasadas.

---

**Bootcamp de Mantenimiento de Software**  
**Universidad Politécnica de Chiapas**  
**Enero - Abril 2026**
