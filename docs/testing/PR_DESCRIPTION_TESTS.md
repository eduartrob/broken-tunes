<!--
Sugerencia de título: [Test/Refactor] Suite de 10 pruebas de regresión y mejora de AuthController (#69)
-->

## Resumen (1 frase)
Implementación de una suite de 10 pruebas de regresión integradas con Pytest y refactorización del controlador de autenticación para asegurar la estabilidad de los flujos core.

## Tipo de cambio
- [ ] Fix (corrección de bug)
- [x] Feat (nueva funcionalidad)
- [x] Refactor (cambios internos sin cambiar comportamiento)
- [ ] Docs (documentación)
- [ ] Chore/CI (configuración, dependencias, pipeline)
- [ ] Perf (mejora de rendimiento)
- [x] Test (tests)
- [ ] No sé

## Contexto / Problema
Era necesario garantizar que los flujos básicos (Registro, Login, Listas de reproducción) funcionen correctamente en cada despliegue. Durante el desarrollo de los tests, se detectó que el `AuthController` tenía inconsistencias al manejar objetos de SQLAlchemy, lo que causaba errores en la base de datos.

## Solución propuesta
- **Suite de Pruebas**: Creación de `backend/tests/regression/test_regression_suite.py` con 10 tests que cubren:
    - Registro exitoso y prevención de duplicados.
    - Login (éxito/fallo) y obtención de perfil con JWT.
    - Creación automática de listas "Todas las canciones" y "Favoritas".
    - CRUD de Playlists y asociación de canciones (N:M).
    - Protecciones de borrado de listas por defecto.
- **Refactorización de AuthController**: Se actualizó el controlador para usar atributos de objetos (`user.id`) en lugar de índices de tuplas y se mejoró el manejo de errores para correos ya registrados.

## Cómo probarlo (pasos)
1.  Desde la raíz del proyecto, activar el entorno virtual o usar el binario directamente:
    `export PYTHONPATH=$PYTHONPATH:. && ./venv/bin/python -m pytest backend/tests/regression/test_regression_suite.py`
2.  Verificar que los 10 tests pasen exitosamente (**PASSED**).

## Evidencia
- **Logs**:
  `tests/regression/test_regression_suite.py ........... [100%]`
  `======================= 10 passed, 13 warnings in 4.92s ========================`

## Impacto / Riesgos
- Cambios rompientes (breaking): No.
- Migraciones / scripts: No aplica.
- Seguridad / Privacidad: Mejora la robustez del sistema de autenticación.

## Riesgo percibido
- [x] Bajo
- [ ] Medio
- [ ] Alto
Motivo (opcional): Son pruebas automatizadas y mejoras internas que no afectan la funcionalidad existente para el usuario final.

## Checklist antes de pedir review
- [x] Probé localmente los casos principales
- [x] Agregué/actualicé tests
- [x] Pasé linters/formatters (si existen)
- [x] Actualicé documentación/README si corresponde
- [x] Vinculé issues: closes #69
- [x] Añadí plan de QA o pasos reproducibles

## Notas para quien revisa (opcional)
- Archivos clave: `backend/app/controllers/authController.py` (refactor) y `backend/tests/regression/test_regression_suite.py` (tests).
- El PR también incluye una ligera aclaración en los mensajes de error de registro para que el frontend pueda mostrarlos correctamente.
