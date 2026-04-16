# CHANGELOG - BROKEN TUNES

**Versión actual:** v3.0.0

Este archivo registra cambios importantes del proyecto. Añade una entrada nueva arriba cada vez que completes un cambio relevante.

---

## ÍNDICE
- [Cómo usar este archivo](#como-usar-este-archivo)  
- [Versionamiento y reglas para cambiar versión](#versionamiento-y-reglas-para-cambiar-versi%C3%B3n)  
- [Historial de cambios](#historial- de-cambios)  
- [Plantilla para nuevas entradas](#plantilla-para-nuevas-entradas)  
- [Preguntas frecuentes (FAQ)](#preguntas-frecuentes-faq)  

---

## Historial de cambios

### [3.0.0] - 2026-04-15
**Mantenimiento Perfectivo y Auditoría (Corte 3)**
- **Infraestructura Avanzada**: Implementación de arquitecturas Docker Multi-Stage (base→app→unittest→pytest) y Docker Profiles para entornos `development` y `staging`.
- **CI/CD**: Integración con GitHub Actions para ejecución automática de pruebas (#118).
- **Seguridad**: Implementación de escaneo de vulnerabilidades con Snyk (#120) y Linting de Dockerfiles con Hadolint (#119).
- **Performance**: Implementación de medición de latencia RTT (PerformanceService) y optimización de base de datos mediante Caché de API (Flask-Caching).
- **Gestión**: Auditoría técnica y financiera final para defensa académica (#117).
- **Calidad**: Expansión a 144 casos de prueba (incluyendo optimización N+1 y streaming).

### [1.5.0] - 2026-03-25
**Mantenimiento Adaptativo e Infraestructura (Corte 2)**
- **Framework**: Migración total del Frontend a Angular 19 (Arquitectura de componentes).
- **Infraestructura**: Orquestación de contenedores con Docker Compose (Multi-entorno).
- **Base de Datos**: Migración de datos a PostgreSQL y gestión con SQLAlchemy.
- **Funcionalidad**: Soporte para carátulas de música vía servidor FTP integrado.
- **Calidad**: Implementación de framework de pruebas de regresión y 124 casos de prueba verificados.

### [1.1.0] - 2026-02-15
**Mantenimiento Correctivo y Documentación (Corte 1)**
- **Seguridad**: Mitigación de vulnerabilidades criticas de SQL Injection y manejo inseguro de credenciales.
- **Correcciones**: Fix de inconsistencias en registros duplicados, sincronización API/FE y limpieza de endpoints obsoletos.
- **Documentación**: Entrega de Diagramas E-R, Historias de Usuario, Casos de Uso y manuales de entorno virtual (venv).

### [Unreleased] - En desarrollo

> **📝 INSTRUCCIONES PARA EL EQUIPO:**
> Agrega tu task aquí abajo siguiendo el formato. NO cambies el archivo `VERSION` todavía.

#### Task #07 - Credenciales vulnerables
- **Tipo:** Arreglado
- **Detalle:** Remediación de credenciales hardcodeadas expuestas públicamente. Eliminación de contraseñas en texto plano del código fuente. Creación de `.gitignore` para prevenir commits de archivos sensibles.
- **Autor:** sujey
- **Issue:** #07

#### Task #23 - Documentación de entorno virtual
- **Tipo:** Agregado
- **Detalle:** Actualización del README con instrucciones para venv.
- **Autor:** palomeque
- **Issue:** #23

### [v1.0.0] - 2026-01-14 - Versión inicial / MVP
- **Tipo:** Agregado  
- **Detalle:** app.py (endpoints básicos: /, /api/songs, /play/<id>, /login); UI básica; esquema inicial.  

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