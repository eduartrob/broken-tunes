# Pruebas Unitarias (50 Casos)
**Proyecto:** Broken Tunes
**Fecha:** 08/01/2026
**Progreso:** 0/50 Completadas

## 1. Matriz de Seguimiento (Checklist)

### 1. Pruebas de Infraestructura y Rutas Base (5 Pruebas)
| ID | Unidad | Escenario | Resultado Esperado |
|----|--------|-----------|--------------------|
| PU-01 | index | Petición GET a la raíz `/` | Código 200 OK |
| PU-02 | index | Verificación de tipo de contenido | Header `Content-Type: text/html` |
| PU-03 | static | Petición a archivo estático `index.html` | Código 200 OK |
| PU-04 | app | Petición a ruta inexistente `/ruta_falsa` | Código 404 Not Found |
| PU-05 | app | Petición con método incorrecto (POST a `/`) | Código 405 Method Not Allowed |

### 2. Pruebas de API: Listado de Canciones (5 Pruebas)
| ID | Unidad | Escenario | Resultado Esperado |
|----|--------|-----------|--------------------|
| PU-06 | api_songs | Petición GET estándar | Retorna JSON con lista de objetos |
| PU-07 | api_songs | Estructura de datos | Cada objeto contiene `id`, `title`, `artist` |
| PU-08 | api_songs | Base de datos vacía | Retorna lista vacía `[]` |
| PU-09 | api_songs | Integridad de datos | Valores coinciden con los de la BD |
| PU-10 | api_songs | Gestión de conexión | Conexión a BD se cierra correctamente |

### 3. Pruebas de API: Listado de Backups (5 Pruebas)
| ID | Unidad | Escenario | Resultado Esperado |
|----|--------|-----------|--------------------|
| PU-11 | api_songs_backup | Petición GET estándar | Retorna JSON con lista de backups |
| PU-12 | api_songs_backup | Campos extendidos | Incluye `backup_note`, `backed_up_by`, `original_song_id` |
| PU-13 | api_songs_backup | Ordenamiento | Lista ordenada por `backed_up_at` DESC |
| PU-14 | api_songs_backup | Formato de fecha | `backed_up_at` es string ISO |
| PU-15 | api_songs_backup | Manejo de error en BD | Error 500 controlado si falla SQL |

### 4. Pruebas de Funcionalidad: Crear Backup (7 Pruebas)
| ID | Unidad | Escenario | Resultado Esperado |
|----|--------|-----------|--------------------|
| PU-16 | api_backup_song | ID de canción válido | Crea registro, retorna `{"ok": true}` |
| PU-17 | api_backup_song | ID de canción inexistente | Código 404 con mensaje de error |
| PU-18 | api_backup_song | Parámetro `note` personalizado | Se guarda la nota en la BD |
| PU-19 | api_backup_song | Parámetro `backed_by` personalizado | Se guarda el usuario en la BD |
| PU-20 | api_backup_song | Valores por defecto | Usa 'web-ui' y 'manual backup' |
| PU-21 | api_backup_song | Copia de BLOB (MP3) | Datos binarios idénticos a original |
| PU-22 | api_backup_song | ID no numérico en URL | Flask rechaza con 404 |

### 5. Pruebas de Reproducción de Audio (8 Pruebas)
| ID | Unidad | Escenario | Resultado Esperado |
|----|--------|-----------|--------------------|
| PU-23 | play_song | ID válido | Stream de bytes, status 200 |
| PU-24 | play_song | Tipo MIME | Header `Content-Type: audio/mpeg` |
| PU-25 | play_song | Nombre de archivo | Header `Content-Disposition` con título |
| PU-26 | play_song | ID inexistente | Código 404 |
| PU-27 | play_song | Seguridad: SQL Injection | `1 OR 1=1` no explota la BD |
| PU-28 | play_song | Caracteres especiales en título | Header HTTP válido |
| PU-29 | play_song | Audio grande | BLOB completo sin cortes |
| PU-30 | play_song | BLOB vacío en BD | Respuesta vacía, status 200 |

### 6. Pruebas de Reproducción de Backups (4 Pruebas)
| ID | Unidad | Escenario | Resultado Esperado |
|----|--------|-----------|--------------------|
| PU-31 | play_backup | ID de backup válido | Retorna audio de tabla backups |
| PU-32 | play_backup | Sufijo de nombre | Archivo termina en `_backup.mp3` |
| PU-33 | play_backup | ID inexistente | Código 404 |
| PU-34 | play_backup | Integridad de datos | Audio corresponde al backup específico |

### 7. Pruebas de Autenticación (5 Pruebas)
| ID | Unidad | Escenario | Resultado Esperado |
|----|--------|-----------|--------------------|
| PU-35 | login | Credenciales correctas | 200 y `{"ok": true}` |
| PU-36 | login | Credenciales incorrectas | 401 Unauthorized |
| PU-37 | login | Campos vacíos | 401 |
| PU-38 | login | Seguridad: SQL Injection | `' OR '1'='1` falla |
| PU-39 | login | Respuesta JSON | Incluye `username` logueado |

### 8. Pruebas de Script de Carga (10 Pruebas)
| ID | Unidad | Escenario | Resultado Esperado |
|----|--------|-----------|--------------------|
| PU-40 | upload_to_db | Carpeta `uploads/` no existe | Advertencia, termina sin error |
| PU-41 | upload_to_db | Archivo MP3 normal | Inserta en tabla `songs` |
| PU-42 | upload_to_db | Archivo `.b64` (Base64) | Decodifica antes de insertar |
| PU-43 | upload_to_db | Base64 inválido | Fallback: inserta raw bytes |
| PU-44 | upload_to_db | Archivo con "backup" en nombre | Inserta en `songs_backup` |
| PU-45 | upload_to_db | Subdirectorios en `uploads/` | Ignora carpetas anidadas |
| PU-46 | upload_to_db | Artista por defecto | Asigna "Uploaded" |
| PU-47 | upload_to_db | Nota de backup automática | Asigna "uploaded backup file" |
| PU-48 | upload_to_db | Error de conexión BD | Captura excepción, continúa |
| PU-49 | upload_to_db | Commit de transacción | `conn.commit()` tras inserción |

### 9. Pruebas de Servidor Legacy (1 Pruebas)
| ID | Unidad | Escenario | Resultado Esperado |
|----|--------|-----------|--------------------|
| PU-50 | server_old | Reproducción `/old/play/<id>` | Crea archivo en `/tmp`, lo sirve |
