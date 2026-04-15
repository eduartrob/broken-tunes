# Orden de Ejecución del Backlog (Eduardo + Sujey)

Recomendación de secuencia para las issues de `backlog_por_rol.md`, respetando dependencias técnicas y prioridad.

**Estado:** Las tareas de la Fase 1, 2 y 3 ya están completadas por ambos roles. Actualmente estamos terminando la Fase 4. La tarea #7 (Framework Regresión) y #6 (Healthchecks) ya fueron realizadas por Eduardo. La siguiente tarea para Eduardo es **#9 Pruebas FTP**.

---

## Resumen de dependencias

| Dependencia | Motivo |
|-------------|--------|
| **Docker** → todo lo demás | Sin contenedores no se puede probar Flask, Postgres ni FTP. |
| **Auth (Sujey)** → Listas (Sujey) | Las listas usan `userId` y JWT; el usuario debe poder registrarse e iniciar sesión. |
| **Auth** → Pruebas HTTP (Sujey) | Las pruebas de API validan login, tokens y códigos de estado. |
| **CRUD Canciones + FTP (Eduardo)** → Pruebas FTP (Eduardo) | Hay que tener implementación antes de testearla. |
| **Framework Regresión (Eduardo)** → Core Regresión (Sujey) | El armazón (pytest.ini, fixtures) va primero; Sujey escribe los 10 casos. |
| **Auth + Songs + Listas** → E2E (Eduardo) | Los E2E cubren flujos completos (usuario, canciones, listas). |
| **Modelo Song + FTP** → Carátulas (Sujey) | Carátulas extienden el modelo y el FTP; es evolutivo y puede ir al final. |

---

## Orden recomendado (por fases)

### Fase 1 — Base (Eduardo)

Todo el equipo necesita un stack estable. La primera ya está hecha.

| # | Responsable | Tarea | Estimación | Notas |
|---|-------------|--------|------------|--------|
| 1 | **Sujey** (hecho) | Configurar entornos Docker (Dev, Staging, Prod) | — | **Completado antes del backlog.** Cerrar issue en GitHub. |
| 2 | **Eduardo** | Configurar CORS del Backend | 0.5 h | Siguiente en la cola. Desbloquea al frontend. |

**Salida de Fase 1:** Backend + DB + FTP corriendo en Docker ✅; pendiente CORS para el FE.

---

### Fase 2 — Lógica core (en paralelo)

Con el stack arriba, se pueden desarrollar en paralelo Auth (Sujey) y Canciones+FTP (Eduardo).

| # | Responsable | Tarea | Estimación | Notas |
|---|-------------|--------|------------|--------|
| 3 | **Sujey** | Controladores y Rutas de Autenticación (Auth) | 2 h | Login, registro, JWT, listas por defecto. Bloqueante para listas y FE. |
| 4 | **Eduardo** | Controladores y CRUD de Canciones + FTP | 2 h | Subida de MP3 a FTP y registro en Postgres. |

**Salida de Fase 2:** Usuarios pueden registrarse/login; canciones se pueden subir y guardar.

---

### Fase 3 — Funcionalidad de listas

| # | Responsable | Tarea | Estimación | Notas |
|---|-------------|--------|------------|--------|
| 5 | **Sujey** | Controladores de Listas de Reproducción | 2 h | Depende de Auth (userId, JWT). Opcional coordinación con Eduardo si las rutas de canciones se consumen aquí. |

**Salida de Fase 3:** Flujo completo de usuario: auth + canciones + listas.

---

### Fase 4 — Resiliencia y regresión

Healthchecks y el framework de regresión mejoran estabilidad y calidad. El armazón de regresión (Eduardo) debe estar antes o en paralelo con los casos que escribe Sujey.

| # | Responsable | Tarea | Estimación | Notas |
|---|-------------|--------|------------|--------|
| 6 | **Eduardo** | Healthchecks para Contenedores Docker | 1 h | Mejora operación una vez Docker está estable. |
| 7 | **Eduardo** | Framework de Pruebas de Regresión (armazón) | 1.5 h | `pytest.ini`, estructura en `backend/tests/regression/`. |
| 8 | **Sujey** | Desarrollo Core de Pruebas de Regresión (10 tests) | 1.5 h | Casos de Auth y listas; depende del armazón de #7. |

**Salida de Fase 4:** Contenedores con healthchecks; suite de regresión base funcionando.

---

### Fase 5 — Pruebas unitarias e integración

Se ejecutan cuando ya existen los controladores y la integración FTP. Se pueden repartir en paralelo.

| # | Responsable | Tarea | Estimación | Notas |
|---|-------------|--------|------------|--------|
| 9 | **Eduardo** | Pruebas Unitarias/Integración FTP (10 tests) | 1.5 h | Después de CRUD Canciones + FTP. |
| 10 | **Sujey** | Pruebas Unitarias Backend HTTP Flask (10 tests) | 1.5 h | Después de Auth (y opcionalmente listas). |
| 11 | **Sujey** | Pruebas Unitarias BD PostgreSQL (10 tests) | 1 h | Fixtures, cascadas, listas por defecto. |

**Salida de Fase 5:** Cobertura de FTP, API y BD.

---

### Fase 6 — E2E y evolutivo

| # | Responsable | Tarea | Estimación | Notas |
|---|-------------|--------|------------|--------|
| 12 | **Eduardo** | Pruebas de Sistema / End to End Backend (30 tests) | 2 h | ✅ Completo: Validado con 100% éxito. |
| 13 | **Sujey** | Evolutivo: Soporte de Carátulas (Imágenes) | 1 h | Prioridad baja; depende de modelo `song` y FTP. |

---

## Vista rápida (orden numérico)

| Orden | Responsable | Tarea | Estado |
|-------|-------------|--------|--------|
| 1 | Sujey | Docker (Dev, Staging, Prod) | ✅ Hecho |
| 2 | Eduardo | CORS | ✅ Hecho |
| 3 | Sujey | Auth (registro, login, JWT) | ✅ Hecho |
| 4 | Eduardo | CRUD Canciones + FTP | ✅ Hecho |
| 5 | Sujey | Listas de reproducción | ✅ Hecho |
| 6 | Eduardo | Healthchecks Docker | ✅ Hecho |
| 7 | Eduardo | Framework regresión | ✅ Hecho |
| 8 | Sujey | Core pruebas regresión (10 tests) | ⬅️ Siguiente Sujey |
| 9 | Eduardo | Pruebas FTP (10 tests) | ⬅️ Siguiente Eduardo |
| 10 | Sujey | Pruebas HTTP Flask (10 tests) | |
| 11 | Sujey | Pruebas BD PostgreSQL (10 tests) | |
| 12 | Eduardo | Pruebas E2E (30 tests) | |
| 13 | Sujey | Carátulas (evolutivo) | |

---

## Paralelización sugerida

- **Fase 2:** Eduardo (Canciones+FTP) y Sujey (Auth) en paralelo tras Fase 1.
- **Fase 4:** Eduardo puede hacer Healthchecks (#6) y Framework regresión (#7); Sujey empieza #8 cuando el armazón esté listo.
- **Fase 5:** Las tres tareas (9, 10, 11) se pueden hacer en paralelo entre los dos.

**Total estimado (si se respeta orden y algo de paralelismo):** ~14–16 h de trabajo efectivo, repartido en ~7–8 h por persona.
