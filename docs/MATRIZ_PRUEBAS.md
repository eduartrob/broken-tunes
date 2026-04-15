# Matriz de Pruebas Unitarias

## Información del Proyecto

| Campo | Valor |
|-------|-------|
| **Proyecto** | Broken Tunes |
| **Versión** | 1.0.0 |
| **Fecha** | 2026-02-05 |
| **Equipo** | Bootcamp Mantenimiento - Equipo F |
| **Total de Pruebas** | 50 |
| **Progreso** | 0/50 (0%) |

---

## Resumen por Categoría

| # | Categoría | Pruebas | Pasadas | Fallidas | Pendientes |
|---|-----------|---------|---------|----------|------------|
| 1 | Infraestructura y Rutas Base | 5 | 0 | 0 | 5 |
| 2 | API: Listado de Canciones | 5 | 0 | 0 | 5 |
| 3 | API: Listado de Backups | 5 | 0 | 0 | 5 |
| 4 | Funcionalidad: Crear Backup | 7 | 0 | 0 | 7 |
| 5 | Reproducción de Audio | 8 | 0 | 0 | 8 |
| 6 | Reproducción de Backups | 4 | 0 | 0 | 4 |
| 7 | Autenticación | 5 | 0 | 0 | 5 |
| 8 | Script de Carga | 10 | 0 | 0 | 10 |
| 9 | Servidor Legacy | 1 | 0 | 0 | 1 |
| | **TOTAL** | **50** | **0** | **0** | **50** |

---

## Matriz de Pruebas

| ID | Categoría | Componente | Escenario de Prueba | Resultado Esperado | Estado |
|:--:|-----------|------------|---------------------|-------------------|:------:|
| PU-01 | Infraestructura | index | Petición GET a la raíz `/` | Código 200 OK | Pendiente |
| PU-02 | Infraestructura | index | Verificación de tipo de contenido | Header `Content-Type: text/html` | Pendiente |
| PU-03 | Infraestructura | static | Petición a archivo estático `index.html` | Código 200 OK | Pendiente |
| PU-04 | Infraestructura | app | Petición a ruta inexistente `/ruta_falsa` | Código 404 Not Found | Pendiente |
| PU-05 | Infraestructura | app | Petición con método incorrecto (POST a `/`) | Código 405 Method Not Allowed | Pendiente |
| PU-06 | API Canciones | api_songs | Petición GET estándar | Retorna JSON con lista de objetos | Pendiente |
| PU-07 | API Canciones | api_songs | Estructura de datos | Cada objeto contiene `id`, `title`, `artist` | Pendiente |
| PU-08 | API Canciones | api_songs | Base de datos vacía | Retorna lista vacía `[]` | Pendiente |
| PU-09 | API Canciones | api_songs | Integridad de datos | Valores coinciden con los de la BD | Pendiente |
| PU-10 | API Canciones | api_songs | Gestión de conexión | Conexión a BD se cierra correctamente | Pendiente |
| PU-11 | API Backups | api_songs_backup | Petición GET estándar | Retorna JSON con lista de backups | Pendiente |
| PU-12 | API Backups | api_songs_backup | Campos extendidos | Incluye `backup_note`, `backed_up_by`, `original_song_id` | Pendiente |
| PU-13 | API Backups | api_songs_backup | Ordenamiento | Lista ordenada por `backed_up_at` DESC | Pendiente |
| PU-14 | API Backups | api_songs_backup | Formato de fecha | `backed_up_at` es string ISO | Pendiente |
| PU-15 | API Backups | api_songs_backup | Manejo de error en BD | Error 500 controlado si falla SQL | Pendiente |
| PU-16 | Crear Backup | api_backup_song | ID de canción válido | Crea registro, retorna `{"ok": true}` | Pendiente |
| PU-17 | Crear Backup | api_backup_song | ID de canción inexistente | Código 404 con mensaje de error | Pendiente |
| PU-18 | Crear Backup | api_backup_song | Parámetro `note` personalizado | Se guarda la nota en la BD | Pendiente |
| PU-19 | Crear Backup | api_backup_song | Parámetro `backed_by` personalizado | Se guarda el usuario en la BD | Pendiente |
| PU-20 | Crear Backup | api_backup_song | Valores por defecto | Usa 'web-ui' y 'manual backup' | Pendiente |
| PU-21 | Crear Backup | api_backup_song | Copia de BLOB (MP3) | Datos binarios idénticos a original | Pendiente |
| PU-22 | Crear Backup | api_backup_song | ID no numérico en URL | Flask rechaza con 404 | Pendiente |
| PU-23 | Reproducción | play_song | ID válido | Stream de bytes, status 200 | Pendiente |
| PU-24 | Reproducción | play_song | Tipo MIME | Header `Content-Type: audio/mpeg` | Pendiente |
| PU-25 | Reproducción | play_song | Nombre de archivo | Header `Content-Disposition` con título | Pendiente |
| PU-26 | Reproducción | play_song | ID inexistente | Código 404 | Pendiente |
| PU-27 | Reproducción | play_song | Seguridad: SQL Injection | `1 OR 1=1` no explota la BD | Pendiente |
| PU-28 | Reproducción | play_song | Caracteres especiales en título | Header HTTP válido | Pendiente |
| PU-29 | Reproducción | play_song | Audio grande | BLOB completo sin cortes | Pendiente |
| PU-30 | Reproducción | play_song | BLOB vacío en BD | Respuesta vacía, status 200 | Pendiente |
| PU-31 | Backups | play_backup | ID de backup válido | Retorna audio de tabla backups | Pendiente |
| PU-32 | Backups | play_backup | Sufijo de nombre | Archivo termina en `_backup.mp3` | Pendiente |
| PU-33 | Backups | play_backup | ID inexistente | Código 404 | Pendiente |
| PU-34 | Backups | play_backup | Integridad de datos | Audio corresponde al backup específico | Pendiente |
| PU-35 | Autenticación | login | Credenciales correctas | 200 y `{"ok": true}` | Pendiente |
| PU-36 | Autenticación | login | Credenciales incorrectas | 401 Unauthorized | Pendiente |
| PU-37 | Autenticación | login | Campos vacíos | 401 | Pendiente |
| PU-38 | Autenticación | login | Seguridad: SQL Injection | `' OR '1'='1` falla | Pendiente |
| PU-39 | Autenticación | login | Respuesta JSON | Incluye `username` logueado | Pendiente |
| PU-40 | Script Carga | upload_to_db | Carpeta `uploads/` no existe | Advertencia, termina sin error | Pendiente |
| PU-41 | Script Carga | upload_to_db | Archivo MP3 normal | Inserta en tabla `songs` | Pendiente |
| PU-42 | Script Carga | upload_to_db | Archivo `.b64` (Base64) | Decodifica antes de insertar | Pendiente |
| PU-43 | Script Carga | upload_to_db | Base64 inválido | Fallback: inserta raw bytes | Pendiente |
| PU-44 | Script Carga | upload_to_db | Archivo con "backup" en nombre | Inserta en `songs_backup` | Pendiente |
| PU-45 | Script Carga | upload_to_db | Subdirectorios en `uploads/` | Ignora carpetas anidadas | Pendiente |
| PU-46 | Script Carga | upload_to_db | Artista por defecto | Asigna "Uploaded" | Pendiente |
| PU-47 | Script Carga | upload_to_db | Nota de backup automática | Asigna "uploaded backup file" | Pendiente |
| PU-48 | Script Carga | upload_to_db | Error de conexión BD | Captura excepción, continúa | Pendiente |
| PU-49 | Script Carga | upload_to_db | Commit de transacción | `conn.commit()` tras inserción | Pendiente |
| PU-50 | Legacy | server_old | Reproducción `/old/play/<id>` | Crea archivo en `/tmp`, lo sirve | Pendiente |

---

## Leyenda de Estados

| Estado | Descripción |
|--------|-------------|
| Pendiente | Prueba no ejecutada |
| Pasada | Resultado esperado obtenido |
| Fallida | Resultado diferente al esperado |
| Bloqueada | Depende de otra prueba o recurso |

---

## Registro de Ejecución

| Fecha | Pruebas Ejecutadas | Pasadas | Fallidas | Ejecutor | Notas |
|-------|-------------------|---------|----------|----------|-------|
| - | - | - | - | - | - |

---

## Enlaces a Evidencia

| Prueba | Tipo | Link |
|--------|------|------|
| - | - | - |

---

## Notas y Observaciones

<!-- Agregar notas importantes aquí -->

---

**Bootcamp de Mantenimiento de Software**  
**Universidad Politécnica de Chiapas**  
**Enero - Abril 2026**
