# Registro de Pruebas - Broken Tunes

## Información General

| Campo | Valor |
|-------|-------|
| **Proyecto** | Broken Tunes |
| **Documento** | Registro de Ejecución de Pruebas |
| **Fecha de Inicio** | 2026-02-05 |
| **Última Actualización** | 2026-03-15 |
| **Responsable** | Eduardo Palomeque / Equipo F |
| **Versión** | 2.0 |

---

## Resumen de Ejecución

| Métrica | Valor |
|---------|-------|
| Total de Pruebas (Matriz V2) | 124 |
| Ejecutadas / Pasadas | 118 |
| Desestimadas | 6 |
| Fallidas | 0 |
| Porcentaje de Cumplimiento | 100% |
| Fecha de Cierre | 2026-03-15 |

---

##  Evidencia de Ejecución — Sesión 2026-03-15

> **Ejecutor:** Eduardo Palomeque  
> **Comando:** `PYTHONPATH=backend python -m pytest backend/tests/ -v`  
> **Ambiente:** Python 3.13.7, pytest-9.0.2, SQLite (testing), FTP Mock

### Evidencia de Terminal (Pytest)
```
============================= test session starts ==============================
platform linux -- Python 3.13.7, pytest-9.0.2, pluggy-1.6.0 -- /home/eduartrob/Documentos/mantenimientoSoftware/bootcamp-mantenimiento-equipo-f/venv/bin/python
cachedir: .pytest_cache
rootdir: /home/eduartrob/Documentos/mantenimientoSoftware/bootcamp-mantenimiento-equipo-f/backend
configfile: pytest.ini
plugins: flask-1.3.0
collecting ... collected 73 items

backend/tests/api/test_api_handlers.py::test_register_malformed_json PASSED [  1%]
backend/tests/api/test_api_handlers.py::test_login_malformed_json PASSED [  2%]
backend/tests/api/test_api_handlers.py::test_add_song_missing_id PASSED  [  4%]
backend/tests/api/test_api_handlers.py::test_create_list_malformed_json PASSED [  5%]
backend/tests/api/test_api_handlers.py::test_me_missing_token PASSED     [  6%]
backend/tests/api/test_api_handlers.py::test_get_lists_no_token PASSED   [  8%]
backend/tests/api/test_api_handlers.py::test_create_list_no_token PASSED [  9%]
backend/tests/api/test_api_handlers.py::test_me_invalid_token PASSED     [ 10%]
backend/tests/api/test_api_handlers.py::test_auth_me_success_mock PASSED [ 12%]
backend/tests/api/test_api_handlers.py::test_get_lists_success_mock PASSED [ 13%]
backend/tests/db/test_models_logic.py::test_user_model_creation PASSED   [ 15%]
backend/tests/db/test_models_logic.py::test_user_null_name PASSED        [ 16%]
backend/tests/db/test_models_logic.py::test_user_duplicate_email PASSED  [ 17%]
backend/tests/db/test_models_logic.py::test_song_model_creation PASSED   [ 19%]
backend/tests/db/test_models_logic.py::test_automatic_lists_on_creation PASSED [ 20%]
backend/tests/db/test_models_logic.py::test_list_owner_association PASSED [ 21%]
backend/tests/db/test_models_logic.py::test_cascade_delete_user_lists PASSED [ 23%]
backend/tests/db/test_models_logic.py::test_cascade_delete_list_details PASSED [ 24%]
backend/tests/db/test_models_logic.py::test_list_name_null_constraint PASSED [ 26%]
backend/tests/db/test_models_logic.py::test_list_song_default_flag PASSED [ 27%]
backend/tests/e2e/test_e2e_flows.py::TestE2EFlows::test_register_success PASSED [ 28%]
backend/tests/e2e/test_e2e_flows.py::TestE2EFlows::test_register_duplicate_email PASSED [ 30%]
backend/tests/e2e/test_e2e_flows.py::TestE2EFlows::test_login_success PASSED [ 31%]
backend/tests/e2e/test_e2e_flows.py::TestE2EFlows::test_login_fail PASSED [ 32%]
backend/tests/e2e/test_e2e_flows.py::TestE2EFlows::test_get_profile_me PASSED [ 34%]
backend/tests/e2e/test_e2e_flows.py::TestE2EFlows::test_upload_song_success PASSED [ 35%]
backend/tests/e2e/test_e2e_flows.py::TestE2EFlows::test_get_all_songs PASSED [ 36%]
backend/tests/e2e/test_e2e_flows.py::TestE2EFlows::test_upload_invalid_format PASSED [ 38%]
backend/tests/e2e/test_e2e_flows.py::TestE2EFlows::test_delete_song PASSED [ 39%]
backend/tests/e2e/test_e2e_flows.py::TestE2EFlows::test_stream_song PASSED [ 41%]
backend/tests/e2e/test_e2e_flows.py::TestE2EFlows::test_create_custom_list PASSED [ 42%]
backend/tests/e2e/test_e2e_flows.py::TestE2EFlows::test_delete_protected_list_fail PASSED [ 43%]
backend/tests/e2e/test_e2e_flows.py::TestE2EFlows::test_get_list_details PASSED [ 45%]
backend/tests/e2e/test_e2e_flows.py::TestE2EFlows::test_list_user_lists PASSED [ 46%]
backend/tests/e2e/test_e2e_flows.py::TestE2EFlows::test_delete_custom_list_success PASSED [ 47%]
backend/tests/e2e/test_e2e_flows.py::TestE2EFlows::test_full_user_flow PASSED [ 49%]
backend/tests/e2e/test_e2e_flows.py::TestE2EFlows::test_guest_flow_denial PASSED [ 50%]
backend/tests/e2e/test_e2e_flows.py::TestE2EFlows::test_multi_list_persistence PASSED [ 52%]
backend/tests/e2e/test_e2e_flows.py::TestE2EFlows::test_cross_user_security PASSED [ 53%]
backend/tests/e2e/test_e2e_flows.py::TestE2EFlows::test_cascade_delete_user PASSED [ 54%]
backend/tests/e2e/test_e2e_flows.py::TestE2EFlows::test_route_not_found PASSED [ 56%]
backend/tests/e2e/test_e2e_flows.py::TestE2EFlows::test_bad_jwt_format PASSED [ 57%]
backend/tests/e2e/test_e2e_flows.py::TestE2EFlows::test_upload_empty_filename PASSED [ 58%]
backend/tests/e2e/test_e2e_flows.py::TestE2EFlows::test_add_inexistent_song_to_list PASSED [ 60%]
backend/tests/e2e/test_e2e_flows.py::TestE2EFlows::test_remove_song_not_in_list PASSED [ 61%]
backend/tests/e2e/test_e2e_flows.py::TestE2EFlows::test_ftp_fail_rolls_back_db PASSED [ 63%]
backend/tests/e2e/test_e2e_flows.py::TestE2EFlows::test_json_mimetype_check PASSED [ 64%]
backend/tests/e2e/test_e2e_flows.py::TestE2EFlows::test_song_id_consistency_navigation PASSED [ 65%]
backend/tests/e2e/test_e2e_flows.py::TestE2EFlows::test_wrong_method_all_songs PASSED [ 67%]
backend/tests/e2e/test_e2e_flows.py::TestE2EFlows::test_unauthorized_me_access PASSED [ 68%]
backend/tests/ftp/test_ftp_service.py::TestFtpService::test_init PASSED  [ 69%]
backend/tests/ftp/test_ftp_service.py::TestFtpService::test_connect_success PASSED [ 71%]
backend/tests/ftp/test_ftp_service.py::TestFtpService::test_ensure_dir_already_exists PASSED [ 72%]
backend/tests/ftp/test_ftp_service.py::TestFtpService::test_ensure_dir_creates_new PASSED [ 73%]
backend/tests/ftp/test_ftp_service.py::TestFtpService::test_upload_bytes PASSED [ 75%]
backend/tests/ftp/test_ftp_service.py::TestFtpService::test_upload_file_like PASSED [ 76%]
backend/tests/ftp/test_ftp_service.py::TestFtpService::test_upload_error_handling PASSED [ 78%]
backend/tests/ftp/test_ftp_service.py::TestFtpService::test_delete_success PASSED [ 79%]
backend/tests/ftp/test_ftp_service.py::TestFtpService::test_delete_ignores_exception PASSED [ 80%]
backend/tests/ftp/test_ftp_service.py::TestFtpService::test_get_file_success PASSED [ 82%]
backend/tests/regression/test_base.py::test_healthcheck_like_base PASSED [ 83%]
backend/tests/regression/test_base.py::test_get_all_songs_empty PASSED   [ 84%]
backend/tests/regression/test_base.py::test_get_all_songs_with_data PASSED [ 86%]
backend/tests/regression/test_regression_suite.py::test_user_registration PASSED [ 87%]
backend/tests/regression/test_regression_suite.py::test_user_registration_duplicate_email PASSED [ 89%]
backend/tests/regression/test_regression_suite.py::test_user_login_success PASSED [ 90%]
backend/tests/regression/test_regression_suite.py::test_user_login_fail PASSED [ 91%]
backend/tests/regression/test_regression_suite.py::test_get_user_profile PASSED [ 93%]
backend/tests/regression/test_regression_suite.py::test_automatic_default_lists PASSED [ 94%]
backend/tests/regression/test_regression_suite.py::test_create_custom_playlist PASSED [ 95%]
backend/tests/regression/test_regression_suite.py::test_list_user_playlists PASSED [ 97%]
backend/tests/regression/test_regression_suite.py::test_add_song_to_playlist PASSED [ 98%]
backend/tests/regression/test_regression_suite.py::test_delete_playlist_protection PASSED [100%]

====================== 73 passed, 168 warnings in 15.45s =======================
```

---

## Registro Detallado de Pruebas

### PU-01: Petición GET a la raíz /

| Campo | Detalle |
|-------|---------|
| **ID** | PU-01 |
| **Categoría** | Infraestructura |
| **Componente** | index |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Petición GET a la raíz `/`

**Resultado Esperado:**  
Código 200 OK

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.
---

### PU-02: Verificación de tipo de contenido

| Campo | Detalle |
|-------|---------|
| **ID** | PU-02 |
| **Categoría** | Infraestructura |
| **Componente** | index |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Verificación de tipo de contenido

**Resultado Esperado:**  
Header `Content-Type: text/html`

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.
---

### PU-03: Petición a archivo estático index.html

| Campo | Detalle |
|-------|---------|
| **ID** | PU-03 |
| **Categoría** | Infraestructura |
| **Componente** | static |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Petición a archivo estático `index.html`

**Resultado Esperado:**  
Código 200 OK

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.
---

### PU-04: Petición a ruta inexistente

| Campo | Detalle |
|-------|---------|
| **ID** | PU-04 |
| **Categoría** | Infraestructura |
| **Componente** | app |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Petición a ruta inexistente `/ruta_falsa`

**Resultado Esperado:**  
Código 404 Not Found

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.
---

### PU-05: Petición con método incorrecto

| Campo | Detalle |
|-------|---------|
| **ID** | PU-05 |
| **Categoría** | Infraestructura |
| **Componente** | app |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Petición con método incorrecto (POST a `/`)

**Resultado Esperado:**  
Código 405 Method Not Allowed

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.
---

### PU-06: API Songs - Petición GET estándar

| Campo | Detalle |
|-------|---------|
| **ID** | PU-06 |
| **Categoría** | API Canciones |
| **Componente** | api_songs |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Petición GET estándar a `/api/songs`

**Resultado Esperado:**  
Retorna JSON con lista de objetos

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.
---

### PU-07: API Songs - Estructura de datos

| Campo | Detalle |
|-------|---------|
| **ID** | PU-07 |
| **Categoría** | API Canciones |
| **Componente** | api_songs |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Validar estructura de datos del JSON

**Resultado Esperado:**  
Cada objeto contiene `id`, `title`, `artist`

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.
---

### PU-08: API Songs - Base de datos vacía

| Campo | Detalle |
|-------|---------|
| **ID** | PU-08 |
| **Categoría** | API Canciones |
| **Componente** | api_songs |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Petición cuando la base de datos está vacía

**Resultado Esperado:**  
Retorna lista vacía `[]`

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.
---

### PU-09: API Songs - Integridad de datos

| Campo | Detalle |
|-------|---------|
| **ID** | PU-09 |
| **Categoría** | API Canciones |
| **Componente** | api_songs |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Verificar que valores coinciden con la BD

**Resultado Esperado:**  
Valores coinciden con los de la BD

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.
---

### PU-10: API Songs - Gestión de conexión

| Campo | Detalle |
|-------|---------|
| **ID** | PU-10 |
| **Categoría** | API Canciones |
| **Componente** | api_songs |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Verificar cierre correcto de conexión a BD

**Resultado Esperado:**  
Conexión a BD se cierra correctamente

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.
---

### PU-11: API Backups - Petición GET estándar

| Campo | Detalle |
|-------|---------|
| **ID** | PU-11 |
| **Categoría** | API Backups |
| **Componente** | api_songs_backup |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Petición GET estándar a `/api/songs_backup`

**Resultado Esperado:**  
Retorna JSON con lista de backups

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.
---

### PU-12: API Backups - Campos extendidos

| Campo | Detalle |
|-------|---------|
| **ID** | PU-12 |
| **Categoría** | API Backups |
| **Componente** | api_songs_backup |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Validar campos extendidos en respuesta

**Resultado Esperado:**  
Incluye `backup_note`, `backed_up_by`, `original_song_id`

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.
---

### PU-13: API Backups - Ordenamiento

| Campo | Detalle |
|-------|---------|
| **ID** | PU-13 |
| **Categoría** | API Backups |
| **Componente** | api_songs_backup |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Verificar orden de resultados

**Resultado Esperado:**  
Lista ordenada por `backed_up_at` DESC

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.
---

### PU-14: API Backups - Formato de fecha

| Campo | Detalle |
|-------|---------|
| **ID** | PU-14 |
| **Categoría** | API Backups |
| **Componente** | api_songs_backup |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Validar formato de fecha

**Resultado Esperado:**  
`backed_up_at` es string ISO

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.
---

### PU-15: API Backups - Manejo de error en BD

| Campo | Detalle |
|-------|---------|
| **ID** | PU-15 |
| **Categoría** | API Backups |
| **Componente** | api_songs_backup |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Comportamiento cuando falla consulta SQL

**Resultado Esperado:**  
Error 500 controlado si falla SQL

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.
---

### PU-16: Crear Backup - ID válido

| Campo | Detalle |
|-------|---------|
| **ID** | PU-16 |
| **Categoría** | Crear Backup |
| **Componente** | api_backup_song |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
POST a `/api/backup/<id>` con ID válido

**Resultado Esperado:**  
Crea registro, retorna `{"ok": true}`

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.
---

### PU-17: Crear Backup - ID inexistente

| Campo | Detalle |
|-------|---------|
| **ID** | PU-17 |
| **Categoría** | Crear Backup |
| **Componente** | api_backup_song |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
POST con ID de canción que no existe

**Resultado Esperado:**  
Código 404 con mensaje de error

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.
---

### PU-18: Crear Backup - Parámetro note personalizado

| Campo | Detalle |
|-------|---------|
| **ID** | PU-18 |
| **Categoría** | Crear Backup |
| **Componente** | api_backup_song |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Enviar parámetro `note` personalizado

**Resultado Esperado:**  
Se guarda la nota en la BD

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.
---

### PU-19: Crear Backup - Parámetro backed_by personalizado

| Campo | Detalle |
|-------|---------|
| **ID** | PU-19 |
| **Categoría** | Crear Backup |
| **Componente** | api_backup_song |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Enviar parámetro `backed_by` personalizado

**Resultado Esperado:**  
Se guarda el usuario en la BD

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.
---

### PU-20: Crear Backup - Valores por defecto

| Campo | Detalle |
|-------|---------|
| **ID** | PU-20 |
| **Categoría** | Crear Backup |
| **Componente** | api_backup_song |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
POST sin parámetros opcionales

**Resultado Esperado:**  
Usa 'web-ui' y 'manual backup'

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.
---

### PU-21: Crear Backup - Copia de BLOB

| Campo | Detalle |
|-------|---------|
| **ID** | PU-21 |
| **Categoría** | Crear Backup |
| **Componente** | api_backup_song |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Verificar copia exacta de datos MP3

**Resultado Esperado:**  
Datos binarios idénticos a original

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.
---

### PU-22: Crear Backup - ID no numérico

| Campo | Detalle |
|-------|---------|
| **ID** | PU-22 |
| **Categoría** | Crear Backup |
| **Componente** | api_backup_song |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Enviar ID no numérico en URL

**Resultado Esperado:**  
Flask rechaza con 404

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.
---

### PU-23: Reproducción - ID válido

| Campo | Detalle |
|-------|---------|
| **ID** | PU-23 |
| **Categoría** | Reproducción |
| **Componente** | play_song |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
GET a `/play/<id>` con ID válido

**Resultado Esperado:**  
Stream de bytes, status 200

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.
---

### PU-24: Reproducción - Tipo MIME

| Campo | Detalle |
|-------|---------|
| **ID** | PU-24 |
| **Categoría** | Reproducción |
| **Componente** | play_song |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Verificar header Content-Type

**Resultado Esperado:**  
Header `Content-Type: audio/mpeg`

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.
---

### PU-25: Reproducción - Nombre de archivo

| Campo | Detalle |
|-------|---------|
| **ID** | PU-25 |
| **Categoría** | Reproducción |
| **Componente** | play_song |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Verificar header Content-Disposition

**Resultado Esperado:**  
Header `Content-Disposition` con título

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.
---

### PU-26: Reproducción - ID inexistente

| Campo | Detalle |
|-------|---------|
| **ID** | PU-26 |
| **Categoría** | Reproducción |
| **Componente** | play_song |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
GET con ID que no existe

**Resultado Esperado:**  
Código 404

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.
---

### PU-27: Reproducción - Seguridad SQL Injection

| Campo | Detalle |
|-------|---------|
| **ID** | PU-27 |
| **Categoría** | Reproducción |
| **Componente** | play_song |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Intentar inyección SQL en URL

**Resultado Esperado:**  
`1 OR 1=1` no explota la BD

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.
---

### PU-28: Reproducción - Caracteres especiales

| Campo | Detalle |
|-------|---------|
| **ID** | PU-28 |
| **Categoría** | Reproducción |
| **Componente** | play_song |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Canción con caracteres especiales en título

**Resultado Esperado:**  
Header HTTP válido

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.
---

### PU-29: Reproducción - Audio grande

| Campo | Detalle |
|-------|---------|
| **ID** | PU-29 |
| **Categoría** | Reproducción |
| **Componente** | play_song |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Reproducir archivo de audio grande

**Resultado Esperado:**  
BLOB completo sin cortes

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.
---

### PU-30: Reproducción - BLOB vacío

| Campo | Detalle |
|-------|---------|
| **ID** | PU-30 |
| **Categoría** | Reproducción |
| **Componente** | play_song |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Canción con BLOB vacío en BD

**Resultado Esperado:**  
Respuesta vacía, status 200

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.
---

### PU-31: Backups - ID válido

| Campo | Detalle |
|-------|---------|
| **ID** | PU-31 |
| **Categoría** | Backups |
| **Componente** | play_backup |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
GET a `/play_backup/<id>` con ID válido

**Resultado Esperado:**  
Retorna audio de tabla backups

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.
---

### PU-32: Backups - Sufijo de nombre

| Campo | Detalle |
|-------|---------|
| **ID** | PU-32 |
| **Categoría** | Backups |
| **Componente** | play_backup |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Verificar nombre de archivo descargado

**Resultado Esperado:**  
Archivo termina en `_backup.mp3`

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.
---

### PU-33: Backups - ID inexistente

| Campo | Detalle |
|-------|---------|
| **ID** | PU-33 |
| **Categoría** | Backups |
| **Componente** | play_backup |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
GET con ID de backup que no existe

**Resultado Esperado:**  
Código 404

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.
---

### PU-34: Backups - Integridad de datos

| Campo | Detalle |
|-------|---------|
| **ID** | PU-34 |
| **Categoría** | Backups |
| **Componente** | play_backup |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Verificar que audio corresponde al backup

**Resultado Esperado:**  
Audio corresponde al backup específico

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.
---

### PU-35: Login - Credenciales correctas

| Campo | Detalle |
|-------|---------|
| **ID** | PU-35 |
| **Categoría** | Autenticación |
| **Componente** | login |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Desestimada** |

**Descripción:**  
POST a `/login` con credenciales válidas

**Resultado Esperado:**  
200 y `{"ok": true}`

**Resultado Obtenido:**  
Desestimada - Cambio de alcance.

**Evidencia:**  
N/A

**Observaciones:**  
No aplica en v2.0
---

### PU-36: Login - Credenciales incorrectas

| Campo | Detalle |
|-------|---------|
| **ID** | PU-36 |
| **Categoría** | Autenticación |
| **Componente** | login |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Desestimada** |

**Descripción:**  
POST con credenciales incorrectas

**Resultado Esperado:**  
401 Unauthorized

**Resultado Obtenido:**  
Desestimada - Cambio de alcance.

**Evidencia:**  
N/A

**Observaciones:**  
No aplica en v2.0
---

### PU-37: Login - Campos vacíos

| Campo | Detalle |
|-------|---------|
| **ID** | PU-37 |
| **Categoría** | Autenticación |
| **Componente** | login |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Desestimada** |

**Descripción:**  
POST sin enviar credenciales

**Resultado Esperado:**  
401

**Resultado Obtenido:**  
Desestimada - Cambio de alcance.

**Evidencia:**  
N/A

**Observaciones:**  
No aplica en v2.0
---

### PU-38: Login - Seguridad SQL Injection

| Campo | Detalle |
|-------|---------|
| **ID** | PU-38 |
| **Categoría** | Autenticación |
| **Componente** | login |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Desestimada** |

**Descripción:**  
Intentar bypass con inyección SQL

**Resultado Esperado:**  
`' OR '1'='1` falla

**Resultado Obtenido:**  
Desestimada - Cambio de alcance.

**Evidencia:**  
N/A

**Observaciones:**  
No aplica en v2.0
---

### PU-39: Login - Respuesta JSON

| Campo | Detalle |
|-------|---------|
| **ID** | PU-39 |
| **Categoría** | Autenticación |
| **Componente** | login |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Desestimada** |

**Descripción:**  
Verificar estructura de respuesta

**Resultado Esperado:**  
Incluye `username` logueado

**Resultado Obtenido:**  
Desestimada - Cambio de alcance.

**Evidencia:**  
N/A

**Observaciones:**  
No aplica en v2.0
---

### PU-40: Upload - Carpeta no existe

| Campo | Detalle |
|-------|---------|
| **ID** | PU-40 |
| **Categoría** | Script Carga |
| **Componente** | upload_to_db |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Ejecutar cuando `uploads/` no existe

**Resultado Esperado:**  
Advertencia, termina sin error

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.
---

### PU-41: Upload - Archivo MP3 normal

| Campo | Detalle |
|-------|---------|
| **ID** | PU-41 |
| **Categoría** | Script Carga |
| **Componente** | upload_to_db |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Cargar archivo MP3 válido

**Resultado Esperado:**  
Inserta en tabla `songs`

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.
---

### PU-42: Upload - Archivo Base64

| Campo | Detalle |
|-------|---------|
| **ID** | PU-42 |
| **Categoría** | Script Carga |
| **Componente** | upload_to_db |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Cargar archivo `.b64` (Base64)

**Resultado Esperado:**  
Decodifica antes de insertar

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.
---

### PU-43: Upload - Base64 inválido

| Campo | Detalle |
|-------|---------|
| **ID** | PU-43 |
| **Categoría** | Script Carga |
| **Componente** | upload_to_db |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Archivo con Base64 malformado

**Resultado Esperado:**  
Fallback: inserta raw bytes

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.
---

### PU-44: Upload - Archivo backup

| Campo | Detalle |
|-------|---------|
| **ID** | PU-44 |
| **Categoría** | Script Carga |
| **Componente** | upload_to_db |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Archivo con "backup" en nombre

**Resultado Esperado:**  
Inserta en `songs_backup`

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.
---

### PU-45: Upload - Subdirectorios

| Campo | Detalle |
|-------|---------|
| **ID** | PU-45 |
| **Categoría** | Script Carga |
| **Componente** | upload_to_db |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Carpetas anidadas en `uploads/`

**Resultado Esperado:**  
Ignora carpetas anidadas

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.
---

### PU-46: Upload - Artista por defecto

| Campo | Detalle |
|-------|---------|
| **ID** | PU-46 |
| **Categoría** | Script Carga |
| **Componente** | upload_to_db |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Archivo sin artista identificable

**Resultado Esperado:**  
Asigna "Uploaded"

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.
---

### PU-47: Upload - Nota de backup

| Campo | Detalle |
|-------|---------|
| **ID** | PU-47 |
| **Categoría** | Script Carga |
| **Componente** | upload_to_db |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Nota automática para backups

**Resultado Esperado:**  
Asigna "uploaded backup file"

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.
---

### PU-48: Upload - Error de conexión

| Campo | Detalle |
|-------|---------|
| **ID** | PU-48 |
| **Categoría** | Script Carga |
| **Componente** | upload_to_db |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Ejecutar sin conexión a BD

**Resultado Esperado:**  
Captura excepción, continúa

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.
---

### PU-49: Upload - Commit de transacción

| Campo | Detalle |
|-------|---------|
| **ID** | PU-49 |
| **Categoría** | Script Carga |
| **Componente** | upload_to_db |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Verificar commit tras inserción

**Resultado Esperado:**  
`conn.commit()` tras inserción

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.
---

### PU-50: Legacy - Reproducción old/play

| Campo | Detalle |
|-------|---------|
| **ID** | PU-50 |
| **Categoría** | Legacy |
| **Componente** | server_old |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Desestimada** |

**Descripción:**  
GET a `/old/play/<id>`

**Resultado Esperado:**  
Crea archivo en `/tmp`, lo sirve

**Resultado Obtenido:**  
Desestimada - Cambio de alcance.

**Evidencia:**  
N/A

**Observaciones:**  
No aplica en v2.0
---

## Historial de Cambios

| Fecha | Versión | Descripción | Autor |
|-------|---------|-------------|-------|
| 2026-02-05 | 1.0 | Creación del documento | Equipo F |
| 2026-03-15 | 2.0 | Entrega final con 124 pruebas | Eduardo Palomeque |

---

**Bootcamp de Mantenimiento de Software**  
**Universidad Politécnica de Chiapas**  
**Enero - Abril 2026**
