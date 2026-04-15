# Pruebas Adicionales - Broken Tunes v2.0 (Matriz de Seguimiento - 124 Pruebas)

---

## 1. Pruebas de Infraestructura y Rutas Base (5 Pruebas)

| ID | Unidad | Escenario | Resultado Esperado |
|---|---|---|---|
| PU-01 | index | Petición GET a la raíz / | Código de estado 200 OK. |
| PU-02 | index | Verificación de tipo de contenido | Header Content-Type debe ser text/html. |
| PU-03 | static | Petición a archivo estático existente index.html | Código de estado 200 OK. |
| PU-04 | app | Petición a ruta inexistente /ruta_falsa | Código de estado 404 Not Found. |
| PU-05 | app | Petición con método incorrecto (POST a /) | Código de estado 405 Method Not Allowed. |

---

## 2. Pruebas de API: Listado de Canciones (5 Pruebas)
Validan el endpoint /api/songs en app.py.

| ID | Unidad | Escenario | Resultado Esperado |
|---|---|---|---|
| PU-06 | api_songs | Petición GET estándar | Retorna JSON con lista de objetos. |
| PU-07 | api_songs | Estructura de datos | Cada objeto contiene claves id, title, artist. |
| PU-08 | api_songs | Base de datos vacía | Retorna una lista vacía []. |
| PU-09 | api_songs | Integridad de datos | Los valores retornados coinciden con los insertados en la BD. |
| PU-10 | api_songs | Gestión de conexión | La conexión a la BD se cierra correctamente tras la consulta. |

---

## 3. Pruebas de API: Listado de Backups (5 Pruebas)
Validan el endpoint /api/songs_backup en app.py.

| ID | Unidad | Escenario | Resultado Esperado |
|---|---|---|---|
| PU-11 | api_songs_backup | Petición GET estándar | Retorna JSON con lista de backups. |
| PU-12 | api_songs_backup | Campos extendidos | Incluye backup_note, backed_up_by, original_song_id. |
| PU-13 | api_songs_backup | Ordenamiento | La lista está ordenada por backed_up_at descendente. |
| PU-14 | api_songs_backup | Formato de fecha | El campo backed_up_at es un string en formato ISO. |
| PU-15 | api_songs_backup | Manejo de error en BD | Retorna error 500 controlado si falla la consulta SQL. |

---

## 4. Pruebas de Funcionalidad: Crear Backup (7 Pruebas)
Validan la lógica de negocio en POST /api/backup/<id>.

| ID | Unidad | Escenario | Resultado Esperado |
|---|---|---|---|
| PU-16 | api_backup_song | ID de canción válido | Crea registro en songs_backup y retorna {"ok": true}. |
| PU-17 | api_backup_song | ID de canción inexistente | Retorna código 404 y mensaje de error. |
| PU-18 | api_backup_song | Parámetro note personalizado | Se guarda la nota enviada en la base de datos. |
| PU-19 | api_backup_song | Parámetro backed_by personalizado | Se guarda el usuario enviado en la base de datos. |
| PU-20 | api_backup_song | Valores por defecto | Si no se envían parámetros, usa 'web-ui' y 'manual backup'. |
| PU-21 | api_backup_song | Copia de BLOB / MP3 | Los datos se copian idénticos de songs a songs_backup. |
| PU-22 | api_backup_song | ID no numérico en URL | Flask rechaza la ruta con 404 antes de ejecutar la función. |

---

## 5. Pruebas de Reproducción de Audio (8 Pruebas)
Validan la descarga y streaming de audio en /play/<id>.

| ID | Unidad | Escenario | Resultado Esperado |
|---|---|---|---|
| PU-23 | play_song | ID válido | Retorna stream de bytes y status 200. |
| PU-24 | play_song | Tipo MIME | Header Content-Type es audio/mpeg. |
| PU-25 | play_song | Nombre de archivo | Header Content-Disposition incluye el título de la canción. |
| PU-26 | play_song | ID inexistente | Retorna código 404. |
| PU-27 | play_song | Seguridad: Inyección SQL | Verificar vulnerabilidad al enviar 1 OR 1=1 en la URL. |
| PU-28 | play_song | Caracteres especiales en título | El nombre de archivo en el header se genera sin romper HTTP. |
| PU-29 | play_song | Archivo de audio grande | El servidor transmite el BLOB/archivo completo sin cortes. |
| PU-30 | play_song | BLOB/Archivo vacío en BD | Retorna respuesta vacía con status 200 (no crashea). |

---

## 6. Pruebas de Reproducción de Backups (4 Pruebas)
Validan /play_backup/<id>.

| ID | Unidad | Escenario | Resultado Esperado |
|---|---|---|---|
| PU-31 | play_backup | ID de backup válido | Retorna el audio almacenado en los backups. |
| PU-32 | play_backup | Sufijo de nombre | El archivo descargado termina en _backup.mp3. |
| PU-33 | play_backup | ID inexistente | Retorna código 404. |
| PU-34 | play_backup | Integridad de datos | El audio corresponde al backup específico. |

---

## 7. Pruebas de Autenticación (5 Pruebas - OBSOLETAS/DESESTIMADAS)
Se omiten al eliminar el módulo de login del alcance del proyecto.

| ID | Unidad | Escenario | Resultado Esperado |
|---|---|---|---|
| PU-35 | login | Credenciales correctas | N/A (Desestimada) |
| PU-36 | login | Credenciales incorrectas | N/A (Desestimada) |
| PU-37 | login | Campos vacíos | N/A (Desestimada) |
| PU-38 | login | Seguridad: Inyección SQL | N/A (Desestimada) |
| PU-39 | login | Respuesta JSON | N/A (Desestimada) |

---

## 8. Pruebas del Script de Carga (10 Pruebas)
Validan la lógica de `upload_to_db.py`.

| ID | Unidad | Escenario | Resultado Esperado |
|---|---|---|---|
| PU-40 | upload_to_db | Carpeta uploads/ no existe | Imprime advertencia y termina sin error. |
| PU-41 | upload_to_db | Archivo MP3 normal | Inserta registro en tabla songs. |
| PU-42 | upload_to_db | Archivo .b64 (Base64) | Decodifica el contenido a binario antes de insertar. |
| PU-43 | upload_to_db | Base64 inválido | Fallback: inserta el contenido tal cual (raw bytes). |
| PU-44 | upload_to_db | Archivo con "backup" en nombre | Inserta registro en tabla songs_backup. |
| PU-45 | upload_to_db | Subdirectorios en uploads/ | Ignora carpetas anidadas. |
| PU-46 | upload_to_db | Artista por defecto | Asigna "Uploaded" si no se deduce otro artista. |
| PU-47 | upload_to_db | Nota de backup automática | Asigna "uploaded backup file" al insertar en backups. |
| PU-48 | upload_to_db | Error de conexión BD | Captura excepción y continúa. |
| PU-49 | upload_to_db | Commit de transacción | Verifica que conn.commit() se llama tras cada inserción exitsa. |

---

## 9. Pruebas de Servidor Legacy y Robustez (1 Prueba - DESESTIMADA)
Validan `server_old.py` que fue removido.

| ID | Unidad | Escenario | Resultado Esperado |
|---|---|---|---|
| PU-50 | server_old | Reproducción /old/play/<id> | N/A (Desestimada) |

---

## 10. Pruebas de Integración - Backend (10 Pruebas)
Validan el correcto levantamiento de contenedores y conexiones en el entorno backend (Docker + PostgreSQL + FTP).

| ID | Unidad | Escenario | Resultado Esperado |
|---|---|---|---|
| PU-51 | docker-compose | Levantamiento de contenedores dev | Los 3 contenedores arrancan con estado "Started". |
| PU-52 | docker-compose.staging | Levantamiento de contenedores staging | Los 3 contenedores arrancan correctamente en puertos de staging. |
| PU-53 | docker-compose.prod | Levantamiento de contenedores prod | Los 4 contenedores (incluyendo nginx) arrancan con estado "Started". |
| PU-54 | docker-compose/.env | Variables de entorno cargadas | POSTGRES_* y FTP_* están disponibles dentro del contenedor flask. |
| PU-55 | config.py/postgres | Conexión Flask a PostgreSQL | Conexión exitosa sin errores de autenticación o red. |
| PU-56 | config.py/ftp | Conexión Flask a FTP | Conexión FTP exitosa, se puede listar el directorio /songs. |
| PU-57 | api_songs | API Songs tras migración a PostgreSQL | Retorna JSON con lista de canciones, status 200. |
| PU-58 | api_songs_backup | API Backups tras migración a PostgreSQL | Retorna JSON con lista de backups, status 200. |
| PU-59 | docker/postgres | Persistencia de datos tras reinicio | Los datos insertados antes del `docker compose restart` siguen disponibles. |
| PU-60 | backend/Dockerfile | Dockerfile construye sin errores | Build exitoso, imagen creada sin errores de dependencias. |

---

## 11. Pruebas de Integración - Frontend (10 Pruebas)
Validan la correcta interacción del frontend con el backend y comportamiento en el navegador.

| ID | Unidad | Escenario | Resultado Esperado |
|---|---|---|---|
| PU-61 | index | Carga de página principal | La página carga completamente sin errores en consola. |
| PU-62 | frontend | Listado de canciones | Cada canción muestra su título y artista en la interfaz. |
| PU-63 | reproductor | Reproductor de audio | El audio se reproduce, muestra progreso y controles funcionales. |
| PU-64 | reproductor | Botón pausa/play | La canción se pausa y reanuda sin perder la posición actual. |
| PU-65 | frontend | Diseño responsive móvil | La interfaz se adapta a pantallas de 375px de ancho sin desbordes. |
| PU-66 | navegación | Navegación entre secciones | Navegación entre canciones y backups funciona sin errores visuales. |
| PU-67 | frontend | Lista de backups | Se muestran nota, usuario y fecha formateados correctamente. |
| PU-68 | frontend | Error cuando backend no responde | Muestra un mensaje amigable, sin crashear si el backend falla. |
| PU-69 | frontend | Crear backup desde interfaz | Se crea backup y aparece confirmación visual al usuario. |
| PU-70 | frontend | Compatibilidad entre navegadores | Funciona correctamente en Chrome y Firefox sin fallos críticos. |

---

## 12. Pruebas de Integración - Base de Datos (10 Pruebas)
Validan la migración a PostgreSQL, la estructura de las tablas y operaciones CRUD.

| ID | Unidad | Escenario | Resultado Esperado |
|---|---|---|---|
| PU-71 | postgres | Conexión a PostgreSQL desde contenedor | Se accede al prompt de PostgreSQL mediante `docker exec`. |
| PU-72 | tabla_users | Tabla users existe | La tabla existe y tiene las columnas id, name, email, passwordHash. |
| PU-73 | tabla_song | Tabla song existe | La tabla existe y tiene las columnas id, title, artist, ftpPath, etc. |
| PU-74 | tabla_listSong | Tabla listSong existe | La tabla existe con campos necesarios para listas de reproducción. |
| PU-75 | tabla_song | Inserción en tabla song | El registro se inserta y consulta correctamente con SELECT. |
| PU-76 | tabla_users | Restricción de unicidad en email | La base de datos rechaza un segundo usuario con el mismo email. |
| PU-77 | tablas_ref | Eliminación en cascada | Listas asociadas se eliminan automáticamente al borrar un usuario. |
| PU-78 | docker_volume | Volumen persistente entre reinicios | Los volúmenes Docker conservan datos tras un `docker compose down/up`. |
| PU-79 | postgres | Respaldo con pg_dump | Se genera el archivo backup.sql correctamente desde el contenedor. |
| PU-80 | postgres | Restauración desde respaldo | La base de datos se restaura sin pérdida de estructura o datos. |

---

## 13. Pruebas de Integración - Archivos / FTP (10 Pruebas)
Validan el almacenamiento y recuperación de MP3 en el contenedor vsftpd.

| ID | Unidad | Escenario | Resultado Esperado |
|---|---|---|---|
| PU-81 | ftp_upload | Subida de MP3 al servidor FTP | El archivo se almacena en el directorio /songs del contenedor FTP. |
| PU-82 | ftp_download | Descarga de MP3 desde FTP | El archivo se descarga y su tamaño coincide con el original. |
| PU-83 | ftp_integrity | Integridad de archivo tras subida | Los bytes originales son idénticos a los almacenados en FTP. |
| PU-84 | ftp_validación | Subida de archivo no MP3 | El sistema rechaza archivos que no son audio, mostrando error. |
| PU-85 | ftp_list | Listado de archivos en FTP | Devuelve la lista de archivos almacenados. |
| PU-86 | ftp_delete | Eliminación de archivo del FTP | El archivo se borra cuando la canción es eliminada en el backend. |
| PU-87 | docker_volume | Persistencia de FTP tras reinicio | Los archivos permanecen en `ftp_data_dev` tras reiniciar Docker. |
| PU-88 | ftp_upload | Subida de archivo grande (+10MB) | Sube completamente sin timeouts o cortes. |
| PU-89 | ftp_upload | Nombre con caracteres especiales | Archivos con tildes o eñes se almacenan/recuperan correctamente. |
| PU-90 | ftp_db_link | Ruta FTP en base de datos | El campo `ftpPath` en la tabla SQL coincide con el archivo en FTP. |

---

## 14. Pruebas de Regresión - Seguridad (10 Pruebas)
Validan que las medidas de seguridad sigan activas en el nuevo ecosistema.

| ID | Unidad | Escenario | Resultado Esperado |
|---|---|---|---|
| PU-91 | seguridad_db | Inyección SQL en API Songs | ' OR 1=1 falla, la BD ignora el payload o falla de forma segura. |
| PU-92 | seguridad_db | Inyección SQL en creación de backup | El payload en campos note o backed_by es sanitizado. |
| PU-93 | seguridad_repo | Credenciales código fuente (.env) | El archivo .env está ignorado por git, no se suben contraseñas. |
| PU-94 | logs_docker | Variables sensibles ocultas en logs | Los logs (docker logs) no exponen `POSTGRES_PASSWORD` ni keys. |
| PU-95 | seguridad_red | Puerto PostgreSQL en prod | El puerto 5432 no está expuesto (solo uso interno en prod). |
| PU-96 | cors | Configuración de CORS | Rechaza peticiones desde orígenes web no autorizados o usa headers. |
| PU-97 | frontend_xss | XSS en campos (como note de backup) | El script `<script>` no se ejecuta, se renderiza como texto. |
| PU-98 | path_traversal | Acceso directo a archivos server | Leer ../../etc/passwd falla y devuelve HTTP 404 o 403. |
| PU-99 | payload_limit | Límite de tamaño de petición | Enviar data extrema (+100MB) provoca un error HTTP 413. |
| PU-100| configuracion | Flask Secret Key no por defecto | `FLASK_SECRET_KEY` no tiene el valor 'change-me'. |

---

## 15. Pruebas de Regresión - Integración (10 Pruebas)
Evalúan los flujos de inicio a fin tocando los tres contenedores principales.

| ID | Unidad | Escenario | Resultado Esperado |
|---|---|---|---|
| PU-101| flujo_upload | Subida completa de canción | MP3 al FTP y metadatos se guardan en PostgreSQL exitosamente. |
| PU-102| flujo_play | Reproducción completa (Front->Back)| Audio streameado desde el FTP hacia backend al reproductor web. |
| PU-103| flujo_backup | Backup completo (Front->BD) | Creación desde frontend guarda en SQL y refresca la lista. |
| PU-104| red_docker | Nombres de contenedores resolubles | Flask puede hacer ping a 'postgres' y a 'ftp' directamente por DNS. |
| PU-105| reconexion | Reiniciar Backend sin perder FTP | Si cae Flask, al revivir vuelve a reconectarse con el FTP. |
| PU-106| reconexion | Reiniciar BD sin backend crash | Si cae Postgres, al volver, la app reanuda sin requerir reinicio. |
| PU-107| logs_arranque| Logs backend en arranque limpio | `docker compose logs flask` inicia sin Tracebacks ni ERRORES. |
| PU-108| docker_ps | Healthcheck de contenedores | Todos reportan estado `Up` o `Healthy` en `docker compose ps`. |
| PU-109| red_frontend | Frontend a API correcta | No hay errores de Network (Rojo) en DevTools (F12) al consultar API. |
| PU-110| flujo_delete | Borrado en cascada (Archivo + BD) | Borrar canción borra el archivo físico en FTP y su fila SQL. |

---

## 16. Pruebas Generales (10 Pruebas)
Pruebas de latencia recursos de Docker y configuración.

| ID | Unidad | Escenario | Resultado Esperado |
|---|---|---|---|
| PU-111| rendimiento | Tiempos respuesta: Lista Canciones | GET /api/songs con latencia esperada menor a 2.0s. |
| PU-112| rendimiento | Tiempos respuesta: Play audio | Inicio rápido de streaming menor a 3.0s al apretar Play. |
| PU-113| recursos | Memoria (docker stats) | Uso de RAM de Flask/PostgresIdle inferior a un umbral razonable. |
| PU-114| config | Completitud de .env.example | Documenta toda la sintaxis esperada por Docker Compose. |
| PU-115| config | Reglas .gitignore | Reglas listando venv, .env, *.pyc e ides. |
| PU-116| config | Dependencias en requirements.txt | psycopg2-binary, gunicorn y dotenv nombrados correctamente en texto. |
| PU-117| rendimiento | 10 peticiones simultáneas (backend)| API maneja test de estrés a /api/songs sin rechazos 5xx. |
| PU-118| recursos | Consumo uso discos de volúmenes | Tamaño `docker system df` dentro de cuota tras 10 subidas reales. |
| PU-119| documentacion| Repaso a README.md (Docker docs) | El documento explica `docker compose up -d` y uso del entorno. |
| PU-120| versioning | Número en Semantic Versioning | Confirmar archivo VERSION mutó con la versión 2.0+ de Broken Tunes. |

---

## 17. Pruebas de Healthcheck - Docker (4 Pruebas)
Validan el estado de salud y operatividad de cada contenedor de infraestructura.

| ID | Unidad | Escenario | Resultado Esperado |
|---|---|---|---|
| PU-121| healthcheck | Contenedor Flask (Backend) | El contenedor `broken_tunes_backend_dev` reporta estado "healthy" o responde a peticiones. |
| PU-122| healthcheck | Contenedor PostgreSQL (DB) | El contenedor `broken_tunes_db_dev` reporta estado "healthy" y acepta conexiones en el puerto 5432. |
| PU-123| healthcheck | Contenedor FTP (vsftpd) | El contenedor `broken_tunes_ftp_dev` reporta estado "healthy" o responde ping en puerto 21. |
| PU-124| healthcheck | Contenedor Nginx (Proxy) | El contenedor de `nginx` en producción arranca correctamente y responde HTTP 200/404. |
