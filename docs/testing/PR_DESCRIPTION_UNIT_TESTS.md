<!--
Sugerencia de título: [Test] Implementación de 10 pruebas unitarias para handlers HTTP (#66)
-->

## Resumen (1 frase)
Implementación de 10 pruebas unitarias para validar el manejo de JSON malformado, la seguridad de tokens JWT y los códigos de estado HTTP en las rutas de Flask.

## Tipo de cambio
- [ ] Fix (corrección de bug)
- [x] Feat (nueva funcionalidad)
- [ ] Refactor (cambios internos sin cambiar comportamiento)
- [ ] Docs (documentación)
- [ ] Chore/CI (configuración, dependencias, pipeline)
- [ ] Perf (mejora de rendimiento)
- [x] Test (tests)
- [ ] No sé

## Contexto / Problema
Era necesario asegurar que los handlers HTTP de la API fueran robustos ante peticiones mal formadas (JSON corrupto) y que las rutas protegidas estuvieran correctamente validadas con JWT, sin depender de la base de datos para estas pruebas.

## Solución propuesta
- **Suite de Pruebas Unitarias**: Se creó `backend/tests/api/test_api_handlers.py`.
- **Uso de Mocks**: Se utilizó `unittest.mock.patch` para simular las respuestas de los controladores, permitiendo probar únicamente la lógica de transporte y validación de Flask.
- **Validaciones**:
    - JSON malformado en registro, login y creación de listas.
    - Acceso no autorizado (sin token) a rutas protegidas.
    - Tokens JWT malformados o inválidos.
    - Verificación de códigos de estado (200, 400, 401, 422).

## Cómo probarlo (pasos)
1.  Desde la carpeta `backend/`, ejecutar:
    `export PYTHONPATH=$PYTHONPATH:. && ../venv/bin/python -m pytest -vv tests/api/test_api_handlers.py`
2.  Verificar que los 10 tests pasen satisfactoriamente.

## Evidencia
- **Logs**:
  `tests/api/test_api_handlers.py::test_register_malformed_json PASSED`
  `...`
  `======================== 10 passed, 8 warnings in 0.31s ========================`

## Impacto / Riesgos
- Cambios rompientes (breaking): No.
- Migraciones / scripts: No aplica.
- Seguridad / Privacidad: Mejora la seguridad al validar el comportamiento de los filtros JWT.

## Riesgo percibido
- [x] Bajo
- [ ] Medio
- [ ] Alto
Motivo (opcional): Son pruebas unitarias aisladas que no afectan el funcionamiento del resto de la aplicación.

## Checklist antes de pedir review
- [x] Probé localmente los casos principales
- [x] Agregué/actualicé tests
- [x] Pasé linters/formatters (si existen)
- [x] Actualicé documentación/README si corresponde
- [x] Vinculé issues: closes #66
- [x] Añadí plan de QA o pasos reproducibles

## Notas para quien revisa (opcional)
- Archivo clave: `backend/tests/api/test_api_handlers.py`.
- Las pruebas son rápidas (menos de 1 segundo) debido al uso de mocks.
