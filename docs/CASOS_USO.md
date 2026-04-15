# Casos de Uso - Broken Tunes

## Información del Proyecto

| Campo | Valor |
|-------|-------|
| **Proyecto** | Broken Tunes |
| **Versión** | 1.0.0 |
| **Fecha** | 2026-02-05 |
| **Equipo** | Bootcamp Mantenimiento - Equipo F |

---

## Actores del Sistema

| Actor | Descripción |
|-------|-------------|
| **Cliente** | Usuario que interactúa con la rockola para escuchar música |
| **DJ** | Usuario con control especial sobre la reproducción |
| **Administrador** | Usuario con permisos para gestionar el sistema |
| **Sistema** | Componentes automáticos del servidor |

---

## Diagrama de Casos de Uso

```
                    ┌─────────────────────────────────────────────────────────┐
                    │                    BROKEN TUNES                          │
                    │                                                          │
    ┌───────┐       │  ┌──────────────────┐    ┌──────────────────┐           │
    │Cliente├───────┼──┤ CU-01 Ver lista  │    │ CU-05 Crear      │           │
    └───┬───┘       │  │ de canciones     │    │ backup canción   │           │
        │           │  └──────────────────┘    └────────┬─────────┘           │
        │           │                                    │                     │
        │           │  ┌──────────────────┐    ┌────────┴─────────┐           │
        ├───────────┼──┤ CU-02 Reproducir │    │ CU-06 Ver lista  │           │
        │           │  │ canción          │    │ de backups       │───────────┼───┐
        │           │  └──────────────────┘    └──────────────────┘           │   │
        │           │                                                          │   │
    ┌───┴───┐       │  ┌──────────────────┐    ┌──────────────────┐           │   │
    │  DJ   ├───────┼──┤ CU-03 Ajustar    │    │ CU-07 Reproducir │           │   │
    └───────┘       │  │ velocidad        │    │ backup           │───────────┼───┤
                    │  └──────────────────┘    └──────────────────┘           │   │
                    │                                                          │   │
    ┌───────┐       │  ┌──────────────────┐    ┌──────────────────┐           │   │
    │ Admin ├───────┼──┤ CU-04 Iniciar    │    │ CU-08 Eliminar   │───────────┼───┤
    └───────┘       │  │ sesión           │    │ backup           │           │   │
                    │  └──────────────────┘    └──────────────────┘           │   │
                    │                                                          │   │
                    │  ┌──────────────────┐    ┌──────────────────┐           │   │
                    │  │ CU-09 Restaurar  │    │ CU-10 Cargar     │───────────┼───┤
                    │  │ backup           │    │ canciones        │           │   │
                    │  └──────────────────┘    └──────────────────┘           │   │
                    │                                                          │   │
                    │  ┌──────────────────┐    ┌──────────────────┐           │   │
                    │  │ CU-11 Consultar  │    │ CU-12 Validar    │           │   │
                    │  │ versión          │    │ credenciales     │           │   │
                    │  └──────────────────┘    └────────┬─────────┘           │   │
                    │                                    │                     │   │
                    │  ┌──────────────────┐    ┌────────┴─────────┐           │   │
                    │  │ CU-13 Gestionar  │    │ CU-14 Decodificar│           │   │
                    │  │ conexión BD      │    │ archivos Base64  │           │   │
                    │  └──────────────────┘    └──────────────────┘           │   │
                    │                                                          │   │
                    │  ┌──────────────────┐                                    │   │
                    │  │ CU-15 Servir     │                                    │   │
                    │  │ archivos MP3     │                                    │   │
                    │  └──────────────────┘                                    │   │
                    │                                                          │   │
                    └─────────────────────────────────────────────────────────┘   │
                                                                                   │
                                                                        ┌──────────┴──┐
                                                                        │Administrador│
                                                                        └─────────────┘
```

---

## Especificación de Casos de Uso

---

### CU-01: Ver lista de canciones

| Campo | Detalle |
|-------|---------|
| **ID** | CU-01 |
| **Nombre** | Ver lista de canciones |
| **Actor Principal** | Cliente |
| **Precondiciones** | El servidor está en ejecución |
| **Postcondiciones** | Se muestra la lista de canciones |

**Flujo Principal:**
1. El usuario accede a la página principal
2. El sistema consulta `/api/songs`
3. El sistema obtiene las canciones de la BD
4. El sistema retorna JSON con id, title, artist
5. La interfaz muestra las canciones en formato de lista

**Flujo Alternativo (3a):** Base de datos vacía
- El sistema retorna una lista vacía `[]`
- La interfaz muestra "No hay canciones disponibles"

---

### CU-02: Reproducir canción

| Campo | Detalle |
|-------|---------|
| **ID** | CU-02 |
| **Nombre** | Reproducir canción |
| **Actor Principal** | Cliente |
| **Precondiciones** | Existe al menos una canción en el sistema |
| **Postcondiciones** | La canción se reproduce en el navegador |

**Flujo Principal:**
1. El usuario hace clic en "Play" de una canción
2. El sistema solicita `/play/<id>`
3. El servidor busca la canción en la BD
4. El servidor retorna el stream de audio
5. El reproductor inicia la reproducción

**Flujo Alternativo (3a):** Canción no encontrada
- El servidor retorna error 404
- La interfaz muestra mensaje de error

---

### CU-03: Ajustar velocidad de reproducción

| Campo | Detalle |
|-------|---------|
| **ID** | CU-03 |
| **Nombre** | Ajustar velocidad de reproducción |
| **Actor Principal** | DJ |
| **Precondiciones** | Hay una canción reproduciéndose |
| **Postcondiciones** | La velocidad se ajusta al valor seleccionado |

**Flujo Principal:**
1. El usuario mueve el control deslizante
2. El sistema captura el nuevo valor (0.5 - 2.0)
3. El sistema aplica `playbackRate` al elemento audio
4. El indicador muestra el valor actual

---

### CU-04: Iniciar sesión

| Campo | Detalle |
|-------|---------|
| **ID** | CU-04 |
| **Nombre** | Iniciar sesión |
| **Actor Principal** | Administrador |
| **Precondiciones** | El usuario tiene credenciales válidas |
| **Postcondiciones** | El usuario queda autenticado |

**Flujo Principal:**
1. El usuario ingresa usuario y contraseña
2. El usuario hace clic en "Login"
3. El sistema envía POST a `/login`
4. El servidor valida contra variables de entorno
5. El servidor retorna `{"ok": true, "role": "admin"}`
6. La interfaz muestra "Logged as admin"

**Flujo Alternativo (4a):** Credenciales incorrectas
- El servidor retorna `{"ok": false}` con código 401
- La interfaz muestra "Login failed"

---

### CU-05: Crear backup de canción

| Campo | Detalle |
|-------|---------|
| **ID** | CU-05 |
| **Nombre** | Crear backup de canción |
| **Actor Principal** | Administrador |
| **Precondiciones** | Existe la canción a respaldar |
| **Postcondiciones** | Se crea registro en songs_backup |

**Flujo Principal:**
1. El usuario hace clic en "Backup" de una canción
2. El sistema envía POST a `/api/backup/<id>`
3. El servidor copia datos a tabla songs_backup
4. El servidor retorna `{"ok": true, "backup_id": X}`
5. La interfaz muestra confirmación
6. Se actualiza la lista de backups

**Flujo Alternativo (3a):** Canción no encontrada
- El servidor retorna error 404
- La interfaz muestra mensaje de error

---

### CU-06: Ver lista de backups

| Campo | Detalle |
|-------|---------|
| **ID** | CU-06 |
| **Nombre** | Ver lista de backups |
| **Actor Principal** | Administrador |
| **Precondiciones** | El servidor está en ejecución |
| **Postcondiciones** | Se muestra la lista de backups |

**Flujo Principal:**
1. El usuario accede a la sección de backups
2. El sistema consulta `/api/songs_backup`
3. El servidor retorna backups ordenados por fecha DESC
4. La interfaz muestra ID, título, fecha y usuario

---

### CU-07: Reproducir backup

| Campo | Detalle |
|-------|---------|
| **ID** | CU-07 |
| **Nombre** | Reproducir backup |
| **Actor Principal** | Administrador |
| **Precondiciones** | Existe al menos un backup |
| **Postcondiciones** | El backup se reproduce |

**Flujo Principal:**
1. El usuario hace clic en "Play" de un backup
2. El sistema solicita `/play_backup/<id>`
3. El servidor busca el backup en la BD
4. El servidor retorna el stream de audio
5. El reproductor inicia la reproducción

---

### CU-08: Eliminar backup

| Campo | Detalle |
|-------|---------|
| **ID** | CU-08 |
| **Nombre** | Eliminar backup |
| **Actor Principal** | Administrador |
| **Precondiciones** | Existe el backup a eliminar |
| **Postcondiciones** | El backup se elimina de la BD |

**Flujo Principal:**
1. El usuario solicita eliminar un backup
2. El sistema envía DELETE a `/api/backup/<id>`
3. El servidor verifica existencia
4. El servidor elimina el registro
5. El sistema retorna confirmación

---

### CU-09: Restaurar backup

| Campo | Detalle |
|-------|---------|
| **ID** | CU-09 |
| **Nombre** | Restaurar backup |
| **Actor Principal** | Administrador |
| **Precondiciones** | Existe el backup a restaurar |
| **Postcondiciones** | Los datos del backup se copian a songs |

**Flujo Principal:**
1. El usuario solicita restaurar un backup
2. El sistema envía POST a `/api/backup/restore/<id>`
3. El servidor copia datos de backup a songs
4. El servidor retorna confirmación
5. La canción original se actualiza

---

### CU-10: Cargar canciones desde archivos

| Campo | Detalle |
|-------|---------|
| **ID** | CU-10 |
| **Nombre** | Cargar canciones desde archivos |
| **Actor Principal** | Administrador |
| **Precondiciones** | Existen archivos en carpeta uploads/ |
| **Postcondiciones** | Las canciones se insertan en la BD |

**Flujo Principal:**
1. El administrador coloca archivos en uploads/
2. El administrador ejecuta `python upload_to_db.py`
3. El script lee cada archivo de la carpeta
4. El script inserta cada archivo en la BD
5. El script muestra confirmación por cada inserción

---

### CU-11: Consultar versión del sistema

| Campo | Detalle |
|-------|---------|
| **ID** | CU-11 |
| **Nombre** | Consultar versión del sistema |
| **Actor Principal** | Administrador |
| **Precondiciones** | El servidor está en ejecución |
| **Postcondiciones** | Se retorna la versión actual |

**Flujo Principal:**
1. El usuario solicita GET a `/api/version`
2. El servidor lee el archivo VERSION
3. El servidor retorna `{"version": "1.0.0"}`

---

### CU-12: Validar credenciales contra entorno

| Campo | Detalle |
|-------|---------|
| **ID** | CU-12 |
| **Nombre** | Validar credenciales contra entorno |
| **Actor Principal** | Sistema |
| **Precondiciones** | Variables de entorno configuradas |
| **Postcondiciones** | Se determina si las credenciales son válidas |

**Flujo Principal:**
1. El sistema recibe username y password
2. El sistema compara contra ADMIN_USERNAME/ADMIN_PASSWORD
3. Si coincide, retorna rol "admin"
4. Si no, compara contra USER_USERNAME/USER_PASSWORD
5. Si coincide, retorna rol "user"
6. Si no, retorna autenticación fallida

---

### CU-13: Gestionar conexión a base de datos

| Campo | Detalle |
|-------|---------|
| **ID** | CU-13 |
| **Nombre** | Gestionar conexión a base de datos |
| **Actor Principal** | Sistema |
| **Precondiciones** | Variables de BD configuradas en .env |
| **Postcondiciones** | Conexión establecida y cerrada correctamente |

**Flujo Principal:**
1. El sistema lee configuración de .env
2. El sistema establece conexión con MySQL
3. El sistema ejecuta operaciones requeridas
4. El sistema cierra la conexión

---

### CU-14: Decodificar archivos Base64

| Campo | Detalle |
|-------|---------|
| **ID** | CU-14 |
| **Nombre** | Decodificar archivos Base64 |
| **Actor Principal** | Sistema |
| **Precondiciones** | Existe archivo .b64 en uploads/ |
| **Postcondiciones** | El contenido se decodifica a binario |

**Flujo Principal:**
1. El script detecta extensión .b64
2. El script lee el contenido del archivo
3. El script decodifica de Base64 a bytes
4. El script inserta los bytes en la BD

**Flujo Alternativo (3a):** Base64 inválido
- El script captura la excepción
- El script inserta el contenido raw

---

### CU-15: Servir archivos MP3 como stream

| Campo | Detalle |
|-------|---------|
| **ID** | CU-15 |
| **Nombre** | Servir archivos MP3 como stream |
| **Actor Principal** | Sistema |
| **Precondiciones** | Existe el audio en la BD |
| **Postcondiciones** | Se retorna stream de audio |

**Flujo Principal:**
1. El sistema recibe petición de audio
2. El sistema consulta BLOB de la BD
3. El sistema convierte a bytes
4. El sistema retorna Response con mimetype audio/mpeg
5. El sistema incluye header Content-Disposition

---

## Matriz de Trazabilidad

| Caso de Uso | Historia de Usuario |
|-------------|---------------------|
| CU-01 | HU-05 |
| CU-02 | HU-01 |
| CU-03 | HU-02 |
| CU-04 | HU-08 |
| CU-05 | HU-03 |
| CU-06 | HU-04 |
| CU-07 | HU-04 |
| CU-08 | HU-03 |
| CU-09 | HU-03 |
| CU-10 | HU-07 |
| CU-11 | HU-09 |
| CU-12 | HU-08 |
| CU-13 | HU-06 |
| CU-14 | HU-07 |
| CU-15 | HU-01 |

---

**Bootcamp de Mantenimiento de Software**  
**Universidad Politécnica de Chiapas**  
**Enero - Abril 2026**
