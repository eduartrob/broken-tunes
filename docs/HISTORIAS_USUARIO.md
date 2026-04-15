# Historias de Usuario - Broken Tunes

## Información del Proyecto

| Campo | Valor |
|-------|-------|
| **Proyecto** | Broken Tunes |
| **Versión** | 1.0.0 |
| **Fecha** | 2026-02-05 |
| **Equipo** | Bootcamp Mantenimiento - Equipo F |

---

## Historias de Usuario

---

### HU-01: Reproducir canción

| Campo | Detalle |
|-------|---------|
| **ID** | HU-01 |
| **Rol** | Cliente del bar |
| **Prioridad** | Alta |
| **Sprint** | 1 |

**Historia:**  
Como **cliente del bar**, quiero **seleccionar y reproducir una canción de la lista** para **escuchar música mientras estoy en el establecimiento**.

**Criterios de Aceptación:**
- [ ] La lista de canciones se muestra al cargar la página
- [ ] Al hacer clic en "Play", la canción comienza a reproducirse
- [ ] El reproductor muestra el título de la canción actual
- [ ] La reproducción continúa sin interrupciones

---

### HU-02: Controlar velocidad de reproducción

| Campo | Detalle |
|-------|---------|
| **ID** | HU-02 |
| **Rol** | DJ del bar |
| **Prioridad** | Alta |
| **Sprint** | 1 |

**Historia:**  
Como **DJ del bar**, quiero **ajustar la velocidad de reproducción de las canciones** para **mezclar música y crear efectos durante eventos**.

**Criterios de Aceptación:**
- [ ] Existe un control deslizante de velocidad (0.5x a 2.0x)
- [ ] El cambio de velocidad se aplica inmediatamente
- [ ] Se muestra el valor actual de velocidad
- [ ] La velocidad se mantiene entre canciones

---

### HU-03: Crear respaldo de canción

| Campo | Detalle |
|-------|---------|
| **ID** | HU-03 |
| **Rol** | Administrador |
| **Prioridad** | Alta |
| **Sprint** | 1 |

**Historia:**  
Como **administrador del sistema**, quiero **crear respaldos de las canciones** para **proteger el contenido ante posibles pérdidas de datos**.

**Criterios de Aceptación:**
- [ ] Existe un botón "Backup" junto a cada canción
- [ ] Al crear backup, se muestra confirmación con el ID del respaldo
- [ ] El backup aparece en la lista de respaldos
- [ ] Los datos del backup son idénticos al original

---

### HU-04: Reproducir respaldo

| Campo | Detalle |
|-------|---------|
| **ID** | HU-04 |
| **Rol** | Administrador |
| **Prioridad** | Media |
| **Sprint** | 2 |

**Historia:**  
Como **administrador del sistema**, quiero **reproducir las copias de respaldo** para **verificar que los backups funcionan correctamente**.

**Criterios de Aceptación:**
- [ ] Los respaldos se listan en una sección separada
- [ ] Se puede reproducir cada backup individualmente
- [ ] El audio del backup es idéntico al original
- [ ] Se muestra información del backup (fecha, usuario)

---

### HU-05: Ver lista de canciones disponibles

| Campo | Detalle |
|-------|---------|
| **ID** | HU-05 |
| **Rol** | Cliente del bar |
| **Prioridad** | Alta |
| **Sprint** | 1 |

**Historia:**  
Como **cliente del bar**, quiero **ver una lista de todas las canciones disponibles** para **elegir qué música quiero escuchar**.

**Criterios de Aceptación:**
- [ ] La lista muestra título y artista de cada canción
- [ ] Las canciones se cargan automáticamente al abrir la página
- [ ] La interfaz es clara y fácil de navegar
- [ ] Se pueden ver al menos 10 canciones sin hacer scroll excesivo

---

### HU-06: Funcionamiento sin internet

| Campo | Detalle |
|-------|---------|
| **ID** | HU-06 |
| **Rol** | Dueño del bar |
| **Prioridad** | Alta |
| **Sprint** | 1 |

**Historia:**  
Como **dueño del bar**, quiero **que la rockola funcione sin conexión a internet** para **garantizar el servicio cuando haya problemas de red**.

**Criterios de Aceptación:**
- [ ] Todas las canciones están almacenadas localmente
- [ ] El sistema funciona con servidor local
- [ ] No se requieren servicios externos para reproducir
- [ ] La base de datos está en la misma máquina

---

### HU-07: Cargar canciones al sistema

| Campo | Detalle |
|-------|---------|
| **ID** | HU-07 |
| **Rol** | Administrador |
| **Prioridad** | Media |
| **Sprint** | 2 |

**Historia:**  
Como **administrador del sistema**, quiero **cargar nuevas canciones a la base de datos** para **ampliar el catálogo musical del bar**.

**Criterios de Aceptación:**
- [ ] Se pueden subir archivos MP3 a la carpeta uploads
- [ ] El script de carga procesa los archivos automáticamente
- [ ] Se asigna título y artista a cada canción
- [ ] Las canciones aparecen en la lista tras recargar

---

### HU-08: Iniciar sesión como administrador

| Campo | Detalle |
|-------|---------|
| **ID** | HU-08 |
| **Rol** | Administrador |
| **Prioridad** | Media |
| **Sprint** | 2 |

**Historia:**  
Como **administrador del sistema**, quiero **iniciar sesión con credenciales** para **acceder a funciones de administración**.

**Criterios de Aceptación:**
- [ ] Existe formulario de login con usuario y contraseña
- [ ] Las credenciales se validan contra el servidor
- [ ] Se muestra mensaje de éxito o error
- [ ] El rol del usuario se almacena para permisos

---

### HU-09: Ver versión del sistema

| Campo | Detalle |
|-------|---------|
| **ID** | HU-09 |
| **Rol** | Técnico de soporte |
| **Prioridad** | Baja |
| **Sprint** | 3 |

**Historia:**  
Como **técnico de soporte**, quiero **consultar la versión instalada del sistema** para **identificar qué funcionalidades están disponibles**.

**Criterios de Aceptación:**
- [ ] Existe endpoint /api/version
- [ ] Retorna la versión en formato JSON
- [ ] La versión sigue formato SemVer (X.Y.Z)
- [ ] El archivo VERSION es la fuente de verdad

---

### HU-10: Interfaz táctil amigable

| Campo | Detalle |
|-------|---------|
| **ID** | HU-10 |
| **Rol** | Cliente del bar |
| **Prioridad** | Alta |
| **Sprint** | 1 |

**Historia:**  
Como **cliente del bar**, quiero **usar una interfaz con botones grandes y claros** para **operar la rockola fácilmente desde una pantalla táctil**.

**Criterios de Aceptación:**
- [ ] Los botones son lo suficientemente grandes para táctil
- [ ] Los colores tienen buen contraste
- [ ] La interfaz es responsiva
- [ ] No hay elementos difíciles de presionar

---

## Resumen

| ID | Historia | Rol | Prioridad |
|----|----------|-----|-----------|
| HU-01 | Reproducir canción | Cliente | Alta |
| HU-02 | Controlar velocidad | DJ | Alta |
| HU-03 | Crear respaldo | Admin | Alta |
| HU-04 | Reproducir respaldo | Admin | Media |
| HU-05 | Ver lista de canciones | Cliente | Alta |
| HU-06 | Funcionamiento offline | Dueño | Alta |
| HU-07 | Cargar canciones | Admin | Media |
| HU-08 | Iniciar sesión | Admin | Media |
| HU-09 | Ver versión del sistema | Técnico | Baja |
| HU-10 | Interfaz táctil | Cliente | Alta |

---

**Bootcamp de Mantenimiento de Software**  
**Universidad Politécnica de Chiapas**  
**Enero - Abril 2026**
