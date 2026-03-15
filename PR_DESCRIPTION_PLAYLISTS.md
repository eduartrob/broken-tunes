<!--
Guía rápida:
- Rellena lo que sepas. Si no sabes, escribe "No sé" o "No aplica".
- Mantén el lenguaje simple. Prioriza claridad sobre tecnicismos.
- Si puedes, añade 1–2 capturas o un video corto.

Sugerencia de título (fuera de este texto): [Fix] / [Feat] / [Chore] – Frase breve
Ej: [Fix] Evitar crash al guardar perfil sin foto
-->

# [Feat] Controladores y Rutas para Listas de Reproducción – Tarea #65

## Resumen (1 frase)
Implementación de endpoints REST para que los usuarios puedan crear, gestionar y añadir canciones a sus listas de reproducción personalizadas.

## Tipo de cambio
- [ ] Fix (corrección de bug)
- [x] Feat (nueva funcionalidad)
- [ ] Refactor (cambios internos sin cambiar comportamiento)
- [ ] Docs (documentación)
- [ ] Chore/CI (configuración, dependencias, pipeline)
- [ ] Perf (mejora de rendimiento)
- [ ] Test (tests)
- [ ] No sé

## Contexto / Problema
Tras la migración a la nueva arquitectura, el sistema necesitaba una forma segura y eficiente de que los usuarios gestionaran sus listas de reproducción y la asociación de canciones (Muchos a Muchos).

## Solución propuesta
1.  **ListSongController**: Se creó el controlador con la lógica para listar, crear y eliminar listas (protegiendo las por defecto).
2.  **Gestión N:M**: Implementación de métodos para añadir (`POST`) y quitar (`DELETE`) canciones de una lista específica.
3.  **Seguridad JWT**: Todas las rutas están protegidas; un usuario solo puede interactuar con sus propias listas.
4.  **SQLAlchemy**: Integración total con los nuevos modelos de datos del proyecto.

## ¿Cómo se probó?
- Se creó un script de verificación `verify_playlists.py` que valida el flujo completo: Login -> Crear Lista -> Añadir Canción -> Ver Detalles -> Quitar Canción -> Borrar Lista.

## Archivos tocados
- `backend/app/controllers/listSongController.py`
- `backend/app/routes/listSongRoutes.py`
- `backend/app/__init__.py`
- `CHANGELOG.md`
- `verify_playlists.py`
