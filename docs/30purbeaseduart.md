# Walkthrough - Implementación de 30 Pruebas E2E (Backend)

Se ha completado con éxito la implementación de la suite de pruebas End-to-End para el backend, alcanzando la meta de 30 escenarios de prueba robustos y automatizados con Pytest.

## Objetivos Cumplidos

- [x] **30 Tests E2E implementados** basados en la [MATRIZ_PRUEBAS_V2.md](file:///home/eduartrob/Documentos/mantenimientoSoftware/bootcamp-mantenimiento-equipo-f/docs/MATRIZ_PRUEBAS_V2.md).
- [x] **Integración Mock FTP:** Validación de flujos de subida, streaming y borrado sin dependencias externas.
- [x] **Seguridad JWT:** Verificación de acceso restringido y protección de rutas.
- [x] **Integridad de Datos:** Validación de consistencia en base de datos y flujos N:M.

## Resumen de Ejecución

```bash
collected 30 items

tests/e2e/test_e2e_flows.py::TestE2EFlows::test_register_success PASSED
tests/e2e/test_e2e_flows.py::TestE2EFlows::test_register_duplicate_email PASSED
tests/e2e/test_e2e_flows.py::TestE2EFlows::test_login_success PASSED
...
tests/e2e/test_e2e_flows.py::TestE2EFlows::test_unauthorized_me_access PASSED

========= 30 passed, 92 warnings in 8.57s =========
```

## Áreas Cubiertas

1. **Autenticación:** Registro de usuarios, manejo de duplicados, login exitoso/fallido y obtención de perfil.
2. **Ciclo de Vida de Canciones:** Subida (Mock FTP), listado, validación de formatos, eliminación y streaming.
3. **Gestión de Listas:** Creación de listas personalizadas, protección de listas por defecto, consulta de detalles y listado por usuario.
4. **Flujos Sistémicos:** Cascada de borrado (Usuario -> Lista -> Canción), flujos de invitado vs usuario registrado.
5. **Casos de Error:** Manejo de 404, validación de JWT mal formado y métodos HTTP incorrectos.

## Evidencia Técnica

Los tests se encuentran en [test_e2e_flows.py](file:///home/eduartrob/Documentos/mantenimientoSoftware/bootcamp-mantenimiento-equipo-f/backend/tests/e2e/test_e2e_flows.py). Se utilizó la configuración base de `pytest` del proyecto para asegurar la limpieza de la base de datos entre ejecuciones.
