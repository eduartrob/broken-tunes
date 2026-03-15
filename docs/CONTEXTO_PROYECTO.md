# Contexto del Proyecto - Broken Tunes (Equipo F)

## Información General
- **Proyecto:** Broken Tunes - Bootcamp Mantenimiento de Software
- **Universidad:** Politécnica de Chiapas, Enero-Abril 2026
- **Repo:** `C1-UPCHIAPAS-ENERO-ABRIL-2025/bootcamp-mantenimiento-equipo-f`
- **Ruta local:** `/home/eduartrob/Documentos/mantenimientoSoftware/bootcamp-mantenimiento-equipo-f`
- **Rama actual de trabajo:** `palomeque/40`
- **Flujo Git:** `feature/rama → PR → dev → staging → prod`
- **Commits:** miércoles y jueves

## Equipo
| Nombre | Rol | Área |
|--------|-----|------|
| Eduardo Palomeque Roblero | Coordinador Técnico | Backend + Gestión |
| Sujey Calderón Martínez | Desarrolladora | Backend |
| Karla Melissa Corral Zárate | Desarrolladora | Frontend + Docs |
| Fernando Manuel Mijangos Rodríguez | Desarrollador | Frontend |

---

## Stack Actual
- **Backend:** Flask (Python 3.13) + MySQL
- **Base de datos:** `broken_tunes` (usuario: `eduartrob`)
- **Tablas:** `songs`, `songs_backup`, `file_index`
- **Credenciales:** en `.env` (DB_HOST, DB_USER, DB_PASSWORD, DB_NAME)
- **Entorno virtual:** `venv/` → activar con `source venv/bin/activate`

---

## Archivos Clave del Proyecto
| Archivo | Descripción |
|---------|-------------|
| `app.py` | API REST Flask principal |
| `upload_to_db.py` | Script de carga de archivos a BD (solo Base64) |
| `backup_db.sql` | Backup limpio de la BD |
| `.env` | Variables de entorno (credenciales) |
| `uploads/` | Carpeta donde se ponen archivos Base64 para subir |

---

## Documentación Existente (en `docs/`)
| Archivo | Contenido |
|---------|-----------|
| `MATRIZ_PRUEBAS.md` | 50 pruebas unitarias definidas |
| `REGISTRO_PRUEBAS.md` | Registro de ejecución de las 50 pruebas |
| `PLAN_REGRESION.md` | Plan PPR-BrokenTunes-v1.0 |
| `HISTORIAS_USUARIO.md` | 10 historias de usuario |
| `CASOS_USO.md` | 15 casos de uso |
| `DIAGRAMA_ER.md` | Diagrama entidad-relación |
| `CHANGELOG.md` | Historial de cambios |

---

## Estado de las 50 Pruebas Unitarias
- **Total:** 50
- **Pasadas:** 47
- **N/A:** 3 (PU-35, PU-36, PU-37 → login eliminado del proyecto)
- **Fallidas:** 0
- **Porcentaje de éxito:** 94%

### Resumen por categoría:
| Categoría | Pruebas | Estado |
|-----------|---------|--------|
| Infraestructura (PU-01 a PU-05) | 5 | ✅ Todas pasaron |
| API Canciones (PU-06 a PU-10) | 5 | ✅ Todas pasaron |
| API Backups (PU-11 a PU-15) | 5 | ✅ Todas pasaron |
| Crear Backup (PU-16 a PU-22) | 7 | ✅ Todas pasaron |
| Reproducción (PU-23 a PU-30) | 8 | ✅ Todas pasaron |
| Backups Play (PU-31 a PU-34) | 4 | ✅ Todas pasaron |
| Autenticación (PU-35 a PU-39) | 5 | ⚠️ 3 N/A, 2 ejecutadas |
| Script Carga (PU-40 a PU-49) | 10 | ✅ Todas pasaron |
| Legacy (PU-50) | 1 | ✅ Pasó (endpoint no existe) |

---

## Endpoints API Actuales (app.py)
```
GET    /                           → Sirve index.html
GET    /api/songs                  → Lista canciones (JSON)
GET    /api/songs_backup           → Lista backups (JSON)
GET    /play/<id>                  → Stream audio de canción
GET    /play_backup/<id>           → Stream audio de backup
POST   /api/backup/<song_id>       → Crear backup de canción
POST   /api/backup/restore/<id>    → Restaurar backup a songs
POST   /api/backup/delete/<id>     → Eliminar backup
```

---

## Correcciones Recientes Realizadas (Issue correctivo en palomeque/40)
1. **`upload_to_db.py`** → Solo acepta archivos Base64 (rechaza MP3 binarios)
2. **`upload_to_db.py`** → Previene duplicados (verifica título+artista antes de insertar)
3. **`app.py`** → Endpoint `/api/backup/restore/<id>` corregido para manejar `original_song_id = NULL`
4. **BD limpia** → Eliminadas canciones con emojis, audio corrupto (<10KB), duplicados
5. **Credenciales** → `upload_to_db.py` ahora lee desde `.env` con `os.getenv()`

---

## Acuerdos Minuta 2 - Rediseño (LO NUEVO)

### Backend (Eduardo + Sujey)
- Arquitectura **MVC**
- Convención de nombres: **camelCase**
- **Docker** con 3 entornos: Dev, Staging, Prod

### Frontend (Fernando + Karla)
- Framework: **Angular** con arquitectura de componentes (swimlane)
- Diseño documentado en **Figma** antes de implementar

---

## Estructura MVC Propuesta (Backend - LO QUE HAREMOS)
```
app/
├── models/
│   ├── songModel.py        ← CRUD canciones (camelCase)
│   └── backupModel.py      ← CRUD backups (camelCase)
├── controllers/
│   ├── songController.py   ← Lógica de negocio canciones
│   └── backupController.py ← Lógica de negocio backups
├── routes/
│   ├── songRoutes.py       ← Rutas /api/songs
│   └── backupRoutes.py     ← Rutas /api/backup
└── config.py               ← Configuración por entorno (dev/staging/prod)
```

## Nuevos Endpoints API REST (para Angular)
```
GET    /api/songs              → Lista canciones
GET    /api/songs/:id/play     → Stream audio
POST   /api/songs              → Crear canción
DELETE /api/songs/:id          → Eliminar canción
GET    /api/backups            → Lista backups
POST   /api/backup/:id         → Crear backup
POST   /api/backup/restore/:id → Restaurar backup
DELETE /api/backup/:id         → Eliminar backup
```

---

## Issues Pendientes del Backend MVC
| ID | Tarea | Responsable | Fecha |
|----|-------|-------------|-------|
| B-01 | Restructurar backend con arquitectura MVC | Eduardo | 15/02 |
| B-02 | Crear modelos camelCase (songModel, backupModel) | Eduardo | 15/02 |
| B-03 | Crear controllers (songController, backupController) | Sujey | 15/02 |
| B-04 | Documentar endpoints API REST | Sujey | 15/02 |
| B-05 | Configurar Docker con 3 entornos | Eduardo | 15/02 |
| B-06 | Pruebas unitarias backend MVC (20 regresión) | Eduardo + Sujey | 14/02 |

## Actividades Generales Pendientes (Minuta)
| ID | Tarea | Responsable | Fecha |
|----|-------|-------------|-------|
| AC-001 | Diseño maquetado frontend en Figma | Fernando | 15/02 |
| AC-002 | Investigar arquitectura frontend Angular | Karla | 12/02 |
| AC-003 | Investigar Suite Test y Smoke Test | Karla | 12/02 |
| AC-004 | Diseñar 30 pruebas unitarias (20 regresión) | Sujey | 14/02 |
| AC-005 | Revisar diagrama ER y arquitectura backend | Eduardo | 15/02 |
| AC-006 | Asignar tareas en backlog GitHub + Documentación | Todo el equipo | 15/02 |

---

## Comandos Útiles
```bash
# Activar entorno virtual
source venv/bin/activate

# Iniciar aplicación
python3 app.py

# Subir archivos a BD (solo Base64)
python3 upload_to_db.py

# Backup de BD
mysqldump -u eduartrob -p broken_tunes > backup_db.sql

# Restaurar BD
mysql -u eduartrob -p broken_tunes < backup_db.sql

# Ver canciones en BD
mysql -u eduartrob -p -e "SELECT id, title, artist, LENGTH(mp3_data) as size FROM broken_tunes.songs;"

# Ver duplicados
mysql -u eduartrob -p -e "SELECT title, artist, COUNT(*) FROM broken_tunes.songs GROUP BY title, artist HAVING COUNT(*) > 1;"
```

---

## Labels de GitHub
- `evolutivo` 🟢 → Nueva funcionalidad
- `correctivo` 🔴 → Fix de bug
- `preventivo` 🟡 → Pruebas/prevención
- `perfectivo` 🔵 → Mejora de calidad
- `documentación` 📄
- `gestión` ⚙️
