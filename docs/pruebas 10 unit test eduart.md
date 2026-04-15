# Walkthrough - Pruebas Unitarias de Sistema FTP

Se ha implementado con éxito una suite de **10 pruebas unitarias** para el [FtpService](file:///home/eduartrob/Documentos/mantenimientoSoftware/bootcamp-mantenimiento-equipo-f/backend/app/services/ftpService.py#9-81) del backend. Estas pruebas garantizan que las operaciones de subida, descarga y eliminación de archivos en el servidor FTP funcionen correctamente y manejen los errores de forma resiliente.

## 🚀 Cambios Realizados
- Creación del directorio de pruebas `backend/tests/ftp/`.
- Implementación de `test_ftp_service.py` con 10 casos de prueba.
- Uso de **Mocks** (`unittest.mock`) para simular el comportamiento de la librería `ftplib.FTP`, evitando la necesidad de un servidor FTP real durante los tests.
- Registro de actividad en el `CHANGELOG.md`.

## 🧪 Pruebas Ejecutadas
Se corrieron los tests desde el entorno virtual con el siguiente resultado:

```bash
tests/ftp/test_ftp_service.py::TestFtpService::test_init PASSED
tests/ftp/test_ftp_service.py::TestFtpService::test_connect_success PASSED
tests/ftp/test_ftp_service.py::TestFtpService::test_ensure_dir_already_exists PASSED
tests/ftp/test_ftp_service.py::TestFtpService::test_ensure_dir_creates_new PASSED
tests/ftp/test_ftp_service.py::TestFtpService::test_upload_bytes PASSED
tests/ftp/test_ftp_service.py::TestFtpService::test_upload_file_like PASSED
tests/ftp/test_ftp_service.py::TestFtpService::test_upload_error_handling PASSED
tests/ftp/test_ftp_service.py::TestFtpService::test_delete_success PASSED
tests/ftp/test_ftp_service.py::TestFtpService::test_delete_ignores_exception PASSED
tests/ftp/test_ftp_service.py::TestFtpService::test_get_file_success PASSED

=============== 10 passed in 0.09s ================
```

## 📦 Entrega
Los cambios han sido guardados y subidos a la rama: `palomeque/73`.
