# CHANGELOG - BROKEN TUNES

**Versión actual:** v3.0.0

Este archivo registra cambios importantes del proyecto para el **Corte 3 (Mantenimiento Perfectivo)**.

---

## Historial de cambios

### [v3.0.0] - 2026-03-26 - Inicio Mantenimiento Perfectivo (Corte 3)
- **Tipo:** Agregado / Mejora
- **Detalle:** Reestructuración de infraestructura y limpieza profunda para la entrega final.
- **Cambios realizados:**
  - **Docker Multi-Stage**: Implementación de arquitecturas eficientes (base→app→unittest→pytest).
  - **Docker Profiles**: Orquestación de entornos `development` y `staging` en un solo archivo core.
  - **Staging Certifier**: Entorno efímero para auditoría con ejecución automática de suite de pruebas.
  - **Reorganización de Raíz**: Limpieza de scripts y documentos hacia carpetas estandarizadas `tests/` y `docs/`.
  - **Matriz de Pruebas v3.0.0**: Expansión a 144 casos de prueba (incluyendo optimización N+1 y streaming).
- **Archivos tocados:** `backend/Dockerfile`, `frontend/Dockerfile`, `docker-compose.yml`, `docs/MATRIZ_PRUEBAS_V3.md`
- **Autor:** eduartrob
- **Issue:** Corte #3 (Final)

---

## Plantilla para nuevas entradas
```
### [vX.Y.Z] - AAAA-MM-DD - Título
- **Tipo:** Agregado/Mejora/Arreglado/Eliminado
- **Detalle:** Descripción breve.
- **Autor:** eduartrob
```

**Bootcamp de Mantenimiento de Software**  
**UPChiapas - Marzo-Abril 2026**