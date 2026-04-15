# frontend/README.md
# Carpeta Frontend — Broken Tunes

## Información

| Campo | Valor |
|-------|-------|
| **Framework** | Angular |
| **Arquitectura** | Componentes (swimlane) |
| **Diseño** | Figma (previa aprobación antes de implementar) |
| **Responsables** | Fernando Mijangos + Karla Corral |

---

## Estado

> ⚠️ Esta carpeta está reservada para el equipo de frontend.
> El equipo de backend **no debe modificar** archivos aquí.

El proyecto Angular se inicializará aquí una vez que el diseño en Figma esté aprobado.

---

## Endpoints API disponibles (Backend)

Referencia completa en [`docs/DIAGRAMA_ER.md`](../docs/DIAGRAMA_ER.md)

### Auth `/api/auth`
| Método | Ruta | Descripción |
|--------|------|-------------|
| POST | `/api/auth/register` | Registro |
| POST | `/api/auth/login` | Login → token |
| POST | `/api/auth/logout` | Logout |
| POST | `/api/auth/recover` | Solicitar reset de contraseña |
| POST | `/api/auth/reset` | Confirmar reset |

### Canciones `/api/songs`
| Método | Ruta | Descripción |
|--------|------|-------------|
| GET | `/api/songs` | Listar canciones |
| POST | `/api/songs` | Subir canción |
| DELETE | `/api/songs/:id` | Eliminar canción |
| GET | `/api/songs/:id/play` | Stream de audio |

### Listas `/api/lists`
| Método | Ruta | Descripción |
|--------|------|-------------|
| GET | `/api/lists` | Listas del usuario |
| POST | `/api/lists` | Crear lista |
| DELETE | `/api/lists/:id` | Eliminar lista |
| POST | `/api/lists/:id/songs` | Agregar canción a lista |
| DELETE | `/api/lists/:id/songs/:songId` | Quitar canción de lista |

---

## Listas de Canciones — Comportamiento para Frontend

Cada usuario tiene **3 tipos de listas** que el frontend debe manejar:

### 1. 🎵 "Todas las canciones" (lista default automática)
- Se crea sola al registrarse el usuario (`isDefault = true`)
- Cada vez que se sube una canción, **se agrega automáticamente** a esta lista
- **El usuario NO puede borrar esta lista**
- El frontend debe mostrarla siempre como la vista principal/biblioteca

### 2. ⭐ "Favoritas" (lista default automática)
- Se crea sola al registrarse (`isDefault = true`)
- El usuario **agrega o quita canciones manualmente**
- **El usuario NO puede borrar esta lista**
- El frontend puede mostrar un botón ⭐ en cada canción para agregarla/quitarla

### 3. 📋 Listas personalizadas (creadas por el usuario)
- El usuario puede **crear** sus propias listas con cualquier nombre
- El usuario puede **borrar** estas listas (solo las personalizadas, no las default)
- Una canción puede estar en **múltiples listas** al mismo tiempo
- El frontend debe permitir: crear lista, ver canciones de la lista, agregar/quitar canciones

---

### Resumen de restricciones importantes para UI

| Lista | ¿Borrable? | ¿Se llena auto? | ¿Usuario agrega manual? |
|-------|-----------|-----------------|------------------------|
| Todas las canciones | ❌ No | ✅ Sí (al subir) | ❌ No aplica |
| Favoritas | ❌ No | ❌ No | ✅ Sí |
| Personalizadas | ✅ Sí | ❌ No | ✅ Sí |

---

### Campo `isDefault` en la API
Las listas default vienen marcadas con `"isDefault": true` en la respuesta de `GET /api/lists`.
Usar ese campo para decidir si mostrar o no el botón de borrar en el frontend.

```json
[
  { "id": 1, "name": "Todas las canciones", "isDefault": true },
  { "id": 2, "name": "Favoritas",           "isDefault": true },
  { "id": 3, "name": "Rock 90s",            "isDefault": false }
]
```

---

**Bootcamp Mantenimiento de Software — Equipo F**
**Universidad Politécnica de Chiapas, Enero-Abril 2026**
