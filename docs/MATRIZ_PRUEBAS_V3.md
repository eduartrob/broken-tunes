# Matriz de Pruebas Adicionales v3.0 (144 Pruebas)

## Información del Proyecto

| Campo | Valor |
|-------|-------|
| **Proyecto** | Broken Tunes |
| **Versión** | 3.0.0 (Mantenimiento Perfectivo) |
| **Fecha** | 2026-03-26 |
| **Equipo** | Bootcamp Mantenimiento - Equipo F |
| **Total de Pruebas** | 144 (Incluye desestimadas) |
| **Progreso** | 124/144 (86%) |

---

## Resumen por Categoría

| # | Categoría | Pruebas | Pasadas | Fallidas | Pendientes |
|---|-----------|---------|---------|----------|------------|
| 1-17 | Pruebas Consolidadas (v2.0) | 124 | 118 | 0 | 6 |
| 18 | Optimización N+1 (Perfectivo) | 4 | 0 | 0 | 4 |
| 19 | Eficiencia de Streaming | 4 | 0 | 0 | 4 |
| 20 | Calidad de Código y Estática | 4 | 0 | 0 | 4 |
| 21 | Rendimiento Frontend / UX | 4 | 0 | 0 | 4 |
| 22 | Seguridad y Despliegue Avanzado| 4 | 0 | 0 | 4 |
| | **TOTAL** | **144** | **118** | **0** | **26** |

---

## Matriz de Seguimiento (Nuevos Casos Perfectivos)

| ID | Categoría | Componente | Escenario de Prueba | Resultado Esperado | Estado |
|:--:|-----------|------------|---------------------|-------------------|:------:|
| PU-125 | Optimización | backend/db | Carga de canciones (Eager Loading) | Se reduce el número de queries a 1 (antes N+1) | **Pendiente** |
| PU-126 | Optimización | backend/db | Carga de listas con canciones | Uso de `joinedload` para evitar queries recursivas | **Pendiente** |
| PU-127 | Optimización | backend/db | Benchmark de respuesta | El tiempo de respuesta baja en un 30% en listas largas | **Pendiente** |
| PU-128 | Optimización | backend/db | Escalabilidad | Respuesta estable con +500 registros en BD | **Pendiente** |
| PU-129 | Streaming | backend/ftp | Streaming por chunks | Envío de audio en fragmentos de 1MB para ahorrar RAM | **Pendiente** |
| PU-130 | Streaming | backend/ftp | Consumo de memoria estable | RAM no escala linealmente con el tamaño del MP3 | **Pendiente** |
| PU-131 | Streaming | frontend/play | Buffering progresivo | El reproductor inicia antes de descargar el 100% | **Pendiente** |
| PU-132 | Streaming | backend/con | Conexiones simultáneas | Maneja 5 streams concurrentes sin bloquear workers | **Pendiente** |
| PU-133 | Calidad | infra/docker | Linting con Hadolint | Dockerfile pasa la validación sin "errors/warnings" | **Pendiente** |
| PU-134 | Calidad | backend/code | Pylint Score | Puntuación de código superior a 8.5/10 | **Pendiente** |
| PU-135 | Calidad | backend/types| MyPy Static Analysis | Cero errores de tipado en lógica crítica | **Pendiente** |
| PU-136 | Calidad | backend/perf | Memory Leak Check | RAM estable tras 100 peticiones secuenciales | **Pendiente** |
| PU-137 | Frontend | frontend/ngx | Bundle Size (Angular 21) | Peso total de la app < 600KB (Gzip/Brotli) | **Pendiente** |
| PU-138 | Frontend | frontend/ngx | Lazy Loading | Módulo de reproducción se carga solo bajo demanda | **Pendiente** |
| PU-139 | Frontend | frontend/ngx | Skeleton Loaders | Muestra placeholders durante la carga de API | **Pendiente** |
| PU-140 | Frontend | frontend/ngx | LCP (Search) | Renderizado de búsqueda inferior a 500ms | **Pendiente** |
| PU-141 | Seguridad | backend/jwt | JWT Refresh Tokens | Sistema permite renovar token sin re-login | **Pendiente** |
| PU-142 | Seguridad | infra/audit | Staging Certifier | Ejecución exitosa del contenedor de auditoría | **Pendiente** |
| PU-143 | Despliegue | docker/env | Multi-stage Layer Size | Imagen final de producción pesa < 200MB | **Pendiente** |
| PU-144 | Despliegue | infra/pg | Index Efficiency | Consultas de búsqueda usan B-Tree Index | **Pendiente** |

---

## Leyenda de Estados

| Estado | Descripción |
|--------|-------------|
| Pendiente | Prueba no ejecutada |
| Pasada | Resultado esperado obtenido |
| Fallida | Resultado diferente al esperado |
| Bloqueada | Depende de otra prueba o recurso |

---

**Bootcamp de Mantenimiento de Software**  
**Universidad Politécnica de Chiapas**  
**Marzo - Abril 2026**
