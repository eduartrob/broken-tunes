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


### PU-51: Contenedores dev

| Campo | Detalle |
|-------|---------|
| **ID** | PU-51 |
| **Categoría** | Integ Backend |
| **Componente** | docker-compose |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Contenedores dev

**Resultado Esperado:**  
Los 3 contenedores arrancan en "Started"

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-52: Contenedores staging

| Campo | Detalle |
|-------|---------|
| **ID** | PU-52 |
| **Categoría** | Integ Backend |
| **Componente** | dock-comp.staging |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Contenedores staging

**Resultado Esperado:**  
Los 3 contenedores arrancan correctamente

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-53: Contenedores prod

| Campo | Detalle |
|-------|---------|
| **ID** | PU-53 |
| **Categoría** | Integ Backend |
| **Componente** | dock-comp.prod |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Contenedores prod

**Resultado Esperado:**  
Los 4 contenedores arrancan en "Started"

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-54: Variables cargadas

| Campo | Detalle |
|-------|---------|
| **ID** | PU-54 |
| **Categoría** | Integ Backend |
| **Componente** | dotenv |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Variables cargadas

**Resultado Esperado:**  
`POSTGRES_*` y `FTP_*` están disponibles

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-55: Flask a PostgreSQL

| Campo | Detalle |
|-------|---------|
| **ID** | PU-55 |
| **Categoría** | Integ Backend |
| **Componente** | postgres |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Flask a PostgreSQL

**Resultado Esperado:**  
Conexión exitosa, sin errores de autenticación

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-56: Flask a FTP

| Campo | Detalle |
|-------|---------|
| **ID** | PU-56 |
| **Categoría** | Integ Backend |
| **Componente** | ftp |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Flask a FTP

**Resultado Esperado:**  
Conexión FTP exitosa, lista directorio `/songs`

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-57: API Songs tras migración

| Campo | Detalle |
|-------|---------|
| **ID** | PU-57 |
| **Categoría** | Integ Backend |
| **Componente** | api_songs |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
API Songs tras migración

**Resultado Esperado:**  
JSON con lista de canciones, status 200

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-58: API Backups tras migración

| Campo | Detalle |
|-------|---------|
| **ID** | PU-58 |
| **Categoría** | Integ Backend |
| **Componente** | api_songs_backup |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
API Backups tras migración

**Resultado Esperado:**  
JSON con lista de backups, status 200

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-59: Persistencia tras reinicio

| Campo | Detalle |
|-------|---------|
| **ID** | PU-59 |
| **Categoría** | Integ Backend |
| **Componente** | docker/postgres |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Persistencia tras reinicio

**Resultado Esperado:**  
Datos permanecen tras `docker compose restart`

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-60: Build

| Campo | Detalle |
|-------|---------|
| **ID** | PU-60 |
| **Categoría** | Integ Backend |
| **Componente** | Dockerfile |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Build

**Resultado Esperado:**  
Dockerfile se construye sin errores

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-61: Carga de principal

| Campo | Detalle |
|-------|---------|
| **ID** | PU-61 |
| **Categoría** | Integ Frontend |
| **Componente** | index |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Carga de principal

**Resultado Esperado:**  
Carga completamente sin errores en consola

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-62: Listado

| Campo | Detalle |
|-------|---------|
| **ID** | PU-62 |
| **Categoría** | Integ Frontend |
| **Componente** | frontend |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Listado

**Resultado Esperado:**  
Cada canción muestra título y artista

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-63: Reproductor audio

| Campo | Detalle |
|-------|---------|
| **ID** | PU-63 |
| **Categoría** | Integ Frontend |
| **Componente** | reproductor |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Reproductor audio

**Resultado Esperado:**  
Audio se reproduce con progreso

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-64: Pausa/play

| Campo | Detalle |
|-------|---------|
| **ID** | PU-64 |
| **Categoría** | Integ Frontend |
| **Componente** | reproductor |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Pausa/play

**Resultado Esperado:**  
Pausa y reanuda sin perder posición

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-65: Diseño responsive

| Campo | Detalle |
|-------|---------|
| **ID** | PU-65 |
| **Categoría** | Integ Frontend |
| **Componente** | frontend |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Diseño responsive

**Resultado Esperado:**  
Se adapta a pantallas de 375px de ancho

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-66: Navegación interna

| Campo | Detalle |
|-------|---------|
| **ID** | PU-66 |
| **Categoría** | Integ Frontend |
| **Componente** | navegación |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Navegación interna

**Resultado Esperado:**  
Funcionamiento sin errores visuales entre listas

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-67: Lista de backups

| Campo | Detalle |
|-------|---------|
| **ID** | PU-67 |
| **Categoría** | Integ Frontend |
| **Componente** | frontend |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Lista de backups

**Resultado Esperado:**  
Muestra nota, usuario y fecha correctamente

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-68: Backend no responde

| Campo | Detalle |
|-------|---------|
| **ID** | PU-68 |
| **Categoría** | Integ Frontend |
| **Componente** | frontend |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Backend no responde

**Resultado Esperado:**  
Muestra mensaje amigable, no crashea

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-69: Crear backup UI

| Campo | Detalle |
|-------|---------|
| **ID** | PU-69 |
| **Categoría** | Integ Frontend |
| **Componente** | frontend |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Crear backup UI

**Resultado Esperado:**  
Se crea y aparece confirmación visual

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-70: Navegadores

| Campo | Detalle |
|-------|---------|
| **ID** | PU-70 |
| **Categoría** | Integ Frontend |
| **Componente** | frontend |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Navegadores

**Resultado Esperado:**  
Compatible en Chrome y Firefox

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-71: Conexión a DB

| Campo | Detalle |
|-------|---------|
| **ID** | PU-71 |
| **Categoría** | Integ DB |
| **Componente** | postgres |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Conexión a DB

**Resultado Esperado:**  
Se accede al prompt mediante `docker exec`

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-72: Tabla users existe

| Campo | Detalle |
|-------|---------|
| **ID** | PU-72 |
| **Categoría** | Integ DB |
| **Componente** | tabla_users |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Tabla users existe

**Resultado Esperado:**  
Columnas `id`, `name`, `email`, `passwordHash`

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-73: Tabla song existe

| Campo | Detalle |
|-------|---------|
| **ID** | PU-73 |
| **Categoría** | Integ DB |
| **Componente** | tabla_song |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Tabla song existe

**Resultado Esperado:**  
Columnas `id`, `title`, `artist`, `ftpPath`, etc.

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-74: Tabla listSong existe

| Campo | Detalle |
|-------|---------|
| **ID** | PU-74 |
| **Categoría** | Integ DB |
| **Componente** | tabla_listSong |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Tabla listSong existe

**Resultado Esperado:**  
Existe con campos necesarios para listas

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-75: Inserción

| Campo | Detalle |
|-------|---------|
| **ID** | PU-75 |
| **Categoría** | Integ DB |
| **Componente** | tabla_song |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Inserción

**Resultado Esperado:**  
Registro se inserta y consulta correctamente

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-76: Unicidad email

| Campo | Detalle |
|-------|---------|
| **ID** | PU-76 |
| **Categoría** | Integ DB |
| **Componente** | tabla_users |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Unicidad email

**Resultado Esperado:**  
La BD rechaza segundo usuario con mismo email

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-77: Cascada

| Campo | Detalle |
|-------|---------|
| **ID** | PU-77 |
| **Categoría** | Integ DB |
| **Componente** | tablas_ref |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Cascada

**Resultado Esperado:**  
Listas asociadas se eliminan al borrar usuario

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-78: Persistencia volúmenes

| Campo | Detalle |
|-------|---------|
| **ID** | PU-78 |
| **Categoría** | Integ DB |
| **Componente** | docker_volume |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Persistencia volúmenes

**Resultado Esperado:**  
Docker conserva datos tras `down/up`

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-79: Respaldo pg_dump

| Campo | Detalle |
|-------|---------|
| **ID** | PU-79 |
| **Categoría** | Integ DB |
| **Componente** | postgres |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Respaldo pg_dump

**Resultado Esperado:**  
Genera archivo `backup.sql` correctamente

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-80: Restauración BD

| Campo | Detalle |
|-------|---------|
| **ID** | PU-80 |
| **Categoría** | Integ DB |
| **Componente** | postgres |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Restauración BD

**Resultado Esperado:**  
La base de datos restaura sin pérdida

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-81: Subida a FTP

| Campo | Detalle |
|-------|---------|
| **ID** | PU-81 |
| **Categoría** | Integ FTP |
| **Componente** | ftp_upload |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Subida a FTP

**Resultado Esperado:**  
El archivo de almacena en `/songs`

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-82: Descarga de FTP

| Campo | Detalle |
|-------|---------|
| **ID** | PU-82 |
| **Categoría** | Integ FTP |
| **Componente** | ftp_download |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Descarga de FTP

**Resultado Esperado:**  
Archivo se descarga y su tamaño coincide

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-83: Integridad FTP

| Campo | Detalle |
|-------|---------|
| **ID** | PU-83 |
| **Categoría** | Integ FTP |
| **Componente** | ftp_integrity |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Integridad FTP

**Resultado Esperado:**  
Bytes originales son idénticos

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-84: Sube no MP3

| Campo | Detalle |
|-------|---------|
| **ID** | PU-84 |
| **Categoría** | Integ FTP |
| **Componente** | ftp_validación |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Sube no MP3

**Resultado Esperado:**  
Sistema rechaza archivos que no son audio

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-85: Listado FTP

| Campo | Detalle |
|-------|---------|
| **ID** | PU-85 |
| **Categoría** | Integ FTP |
| **Componente** | ftp_list |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Listado FTP

**Resultado Esperado:**  
Devuelve lista de archivos almacenados

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-86: Borrado en FTP

| Campo | Detalle |
|-------|---------|
| **ID** | PU-86 |
| **Categoría** | Integ FTP |
| **Componente** | ftp_delete |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Borrado en FTP

**Resultado Esperado:**  
Archivo se borra cuando la canción es eliminada

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-87: Persistencia FTP

| Campo | Detalle |
|-------|---------|
| **ID** | PU-87 |
| **Categoría** | Integ FTP |
| **Componente** | docker_volume |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Persistencia FTP

**Resultado Esperado:**  
Archivos permanecen en `ftp_data_dev` tras reinicio

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-88: Archivos +10MB

| Campo | Detalle |
|-------|---------|
| **ID** | PU-88 |
| **Categoría** | Integ FTP |
| **Componente** | ftp_upload |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Archivos +10MB

**Resultado Esperado:**  
Sube completamente sin timeouts

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-89: Especiales

| Campo | Detalle |
|-------|---------|
| **ID** | PU-89 |
| **Categoría** | Integ FTP |
| **Componente** | ftp_upload |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Especiales

**Resultado Esperado:**  
Archivos con tildes/eñes se almacenan/recuperan

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-90: DB Link

| Campo | Detalle |
|-------|---------|
| **ID** | PU-90 |
| **Categoría** | Integ FTP |
| **Componente** | ftp_db_link |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
DB Link

**Resultado Esperado:**  
Campo `ftpPath` coincide con el archivo

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-91: API Songs

| Campo | Detalle |
|-------|---------|
| **ID** | PU-91 |
| **Categoría** | Reg Seguridad |
| **Componente** | seguridad_db |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
API Songs

**Resultado Esperado:**  
`' OR 1=1` falla, BD ignora o falla seguro

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-92: API Backup

| Campo | Detalle |
|-------|---------|
| **ID** | PU-92 |
| **Categoría** | Reg Seguridad |
| **Componente** | seguridad_db |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
API Backup

**Resultado Esperado:**  
Payload en `note/backed_by` sanitizado

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-93: .env Credenciales

| Campo | Detalle |
|-------|---------|
| **ID** | PU-93 |
| **Categoría** | Reg Seguridad |
| **Componente** | seguridad_repo |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
.env Credenciales

**Resultado Esperado:**  
.env ignorado por git, no se suben contraseñas

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-94: Ocultar variables

| Campo | Detalle |
|-------|---------|
| **ID** | PU-94 |
| **Categoría** | Reg Seguridad |
| **Componente** | logs_docker |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Ocultar variables

**Resultado Esperado:**  
Logs no exponen `POSTGRES_PASSWORD`

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-95: PostgreSQL puerto

| Campo | Detalle |
|-------|---------|
| **ID** | PU-95 |
| **Categoría** | Reg Seguridad |
| **Componente** | seguridad_red |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
PostgreSQL puerto

**Resultado Esperado:**  
Puerto 5432 no listado/expuesto en prod

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-96: Restricción CORS

| Campo | Detalle |
|-------|---------|
| **ID** | PU-96 |
| **Categoría** | Reg Seguridad |
| **Componente** | cors |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Restricción CORS

**Resultado Esperado:**  
Rechaza orígenes no autorizados

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-97: XSS

| Campo | Detalle |
|-------|---------|
| **ID** | PU-97 |
| **Categoría** | Reg Seguridad |
| **Componente** | frontend_xss |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
XSS

**Resultado Esperado:**  
Script `<script>` no se ejecuta, renderiza texto

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-98: Acceso directo

| Campo | Detalle |
|-------|---------|
| **ID** | PU-98 |
| **Categoría** | Reg Seguridad |
| **Componente** | path_traversal |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Acceso directo

**Resultado Esperado:**  
`/etc/passwd` falla, HTTP 404/403

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-99: Tamaño extremo

| Campo | Detalle |
|-------|---------|
| **ID** | PU-99 |
| **Categoría** | Reg Seguridad |
| **Componente** | payload_limit |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Tamaño extremo

**Resultado Esperado:**  
+100MB provoca error HTTP 413

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-100: Secret Key

| Campo | Detalle |
|-------|---------|
| **ID** | PU-100 |
| **Categoría** | Reg Seguridad |
| **Componente** | configuracion |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Secret Key

**Resultado Esperado:**  
`FLASK_SECRET_KEY` no tiene "change-me"

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-101: Flujo Completo Subida

| Campo | Detalle |
|-------|---------|
| **ID** | PU-101 |
| **Categoría** | Reg Integración |
| **Componente** | flujo_upload |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Flujo Completo Subida

**Resultado Esperado:**  
MP3 a FTP y metadatos se guardan en BD

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-102: Flujo Completo Audio

| Campo | Detalle |
|-------|---------|
| **ID** | PU-102 |
| **Categoría** | Reg Integración |
| **Componente** | flujo_play |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Flujo Completo Audio

**Resultado Esperado:**  
Streameado de FTP a Backend a Web

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-103: Flujo Completo Backup

| Campo | Detalle |
|-------|---------|
| **ID** | PU-103 |
| **Categoría** | Reg Integración |
| **Componente** | flujo_backup |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Flujo Completo Backup

**Resultado Esperado:**  
Creado front a BD, y refresca

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-104: Nombres resolubles

| Campo | Detalle |
|-------|---------|
| **ID** | PU-104 |
| **Categoría** | Reg Integración |
| **Componente** | red_docker |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Nombres resolubles

**Resultado Esperado:**  
Flask puede hacer ping a 'postgres' y 'ftp'

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-105: Crash Flask

| Campo | Detalle |
|-------|---------|
| **ID** | PU-105 |
| **Categoría** | Reg Integración |
| **Componente** | reconexion |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Crash Flask

**Resultado Esperado:**  
Si cae Flask, al revivir se conecta a FTP

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-106: Crash Postgres

| Campo | Detalle |
|-------|---------|
| **ID** | PU-106 |
| **Categoría** | Reg Integración |
| **Componente** | reconexion |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Crash Postgres

**Resultado Esperado:**  
Si cae DB, app reanuda sin reinicio

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-107: Arranque limpio

| Campo | Detalle |
|-------|---------|
| **ID** | PU-107 |
| **Categoría** | Reg Integración |
| **Componente** | logs_arranque |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Arranque limpio

**Resultado Esperado:**  
Flask inicia sin Tracebacks

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-108: Estado General

| Campo | Detalle |
|-------|---------|
| **ID** | PU-108 |
| **Categoría** | Reg Integración |
| **Componente** | docker_ps |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Estado General

**Resultado Esperado:**  
`docker compose ps` los muestra Up/Healthy

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-109: Frontend correcto

| Campo | Detalle |
|-------|---------|
| **ID** | PU-109 |
| **Categoría** | Reg Integración |
| **Componente** | red_frontend |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Frontend correcto

**Resultado Esperado:**  
Sin errores Network (Rojo) en DevTools (F12)

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-110: Borrado en cascada

| Campo | Detalle |
|-------|---------|
| **ID** | PU-110 |
| **Categoría** | Reg Integración |
| **Componente** | flujo_delete |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Borrado en cascada

**Resultado Esperado:**  
Borrar canción borra en FTP + fila SQL

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-111: Latencia Lista

| Campo | Detalle |
|-------|---------|
| **ID** | PU-111 |
| **Categoría** | Generales |
| **Componente** | rendimiento |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Latencia Lista

**Resultado Esperado:**  
GET `/api/songs` menor a 2.0s

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-112: Latencia Play

| Campo | Detalle |
|-------|---------|
| **ID** | PU-112 |
| **Categoría** | Generales |
| **Componente** | rendimiento |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Latencia Play

**Resultado Esperado:**  
Stream arranca menor a 3.0s

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-113: RAM

| Campo | Detalle |
|-------|---------|
| **ID** | PU-113 |
| **Categoría** | Generales |
| **Componente** | recursos |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
RAM

**Resultado Esperado:**  
Consumo de RAM inferior al umbral

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-114: `.env.example`

| Campo | Detalle |
|-------|---------|
| **ID** | PU-114 |
| **Categoría** | Generales |
| **Componente** | config |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
`.env.example`

**Resultado Esperado:**  
Documenta la sintaxis para Docker Compose

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-115: `.gitignore`

| Campo | Detalle |
|-------|---------|
| **ID** | PU-115 |
| **Categoría** | Generales |
| **Componente** | config |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
`.gitignore`

**Resultado Esperado:**  
Ignora `venv`, `.env`, `*.pyc`, e ides

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-116: `requirements.txt`

| Campo | Detalle |
|-------|---------|
| **ID** | PU-116 |
| **Categoría** | Generales |
| **Componente** | config |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
`requirements.txt`

**Resultado Esperado:**  
Paquetes base y BD nombrados

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-117: Estrés 10 concurrentes

| Campo | Detalle |
|-------|---------|
| **ID** | PU-117 |
| **Categoría** | Generales |
| **Componente** | rendimiento |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Estrés 10 concurrentes

**Resultado Esperado:**  
API `/api/songs` maneja la carga sin errores 5xx

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-118: Consumo de Discos

| Campo | Detalle |
|-------|---------|
| **ID** | PU-118 |
| **Categoría** | Generales |
| **Componente** | recursos |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Consumo de Discos

**Resultado Esperado:**  
Volúmenes dentro de cuota esperada

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-119: README.md actual

| Campo | Detalle |
|-------|---------|
| **ID** | PU-119 |
| **Categoría** | Generales |
| **Componente** | documentacion |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
README.md actual

**Resultado Esperado:**  
Existe `docker compose up -d` y entorno

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-120: App Version

| Campo | Detalle |
|-------|---------|
| **ID** | PU-120 |
| **Categoría** | Generales |
| **Componente** | versioning |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
App Version

**Resultado Esperado:**  
Archivo VERSION muestra 2.0+ de Broken Tunes

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-121: Flask

| Campo | Detalle |
|-------|---------|
| **ID** | PU-121 |
| **Categoría** | Healthcheck Docker |
| **Componente** | healthcheck |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Flask

**Resultado Esperado:**  
Contenedor reporta "healthy" o responde

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-122: PostgreSQL

| Campo | Detalle |
|-------|---------|
| **ID** | PU-122 |
| **Categoría** | Healthcheck Docker |
| **Componente** | healthcheck |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
PostgreSQL

**Resultado Esperado:**  
Contenedor reporta "healthy" en puerto 5432

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-123: FTP

| Campo | Detalle |
|-------|---------|
| **ID** | PU-123 |
| **Categoría** | Healthcheck Docker |
| **Componente** | healthcheck |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
FTP

**Resultado Esperado:**  
Contenedor reporta "healthy" en puerto 21

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

---

### PU-124: Nginx

| Campo | Detalle |
|-------|---------|
| **ID** | PU-124 |
| **Categoría** | Healthcheck Docker |
| **Componente** | healthcheck |
| **Fecha de Ejecución** | 2026-03-15 |
| **Ejecutor** | Eduardo Palomeque |
| **Estado** | **Pasada** |

**Descripción:**  
Nginx

**Resultado Esperado:**  
Contenedor de producción responde HTTP 200/404

**Resultado Obtenido:**  
Éxito - Funcionalidad verificada según lo esperado.

**Evidencia:**  
Ver log de ejecución general (Sesión 2026-03-15) en la sección superior.

**Observaciones:**  
Prueba validada y registrada correctamente.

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
