# Documentación Técnica - Broken Tunes

## Información del Proyecto

| Campo | Valor |
|-------|-------|
| **Proyecto** | Broken Tunes |
| **Versión** | 1.0.0 |
| **Fecha** | 2026-02-11 |
| **Equipo** | Bootcamp Mantenimiento - Equipo F |

---

## 1. Historias de Usuario

A continuación se describen las historias de usuario que definen las funcionalidades clave del sistema desde la perspectiva del usuario final.

### HU-01: Reproducir canción
**Como** cliente del bar, **quiero** seleccionar y reproducir una canción de la lista **para** escuchar música mientras estoy en el establecimiento.
- **Criterios de Aceptación:**
    - [ ] La lista de canciones se muestra al cargar la página
    - [ ] Al hacer clic en "Play", la canción comienza a reproducirse
    - [ ] El reproductor muestra el título de la canción actual
    - [ ] La reproducción continúa sin interrupciones

### HU-02: Controlar velocidad de reproducción
**Como** DJ del bar, **quiero** ajustar la velocidad de reproducción de las canciones **para** mezclar música y crear efectos durante eventos.
- **Criterios de Aceptación:**
    - [ ] Existe un control deslizante de velocidad (0.5x a 2.0x)
    - [ ] El cambio de velocidad se aplica inmediatamente
    - [ ] Se muestra el valor actual de velocidad
    - [ ] La velocidad se mantiene entre canciones

### HU-03: Crear respaldo de canción
**Como** administrador del sistema, **quiero** crear respaldos de las canciones **para** proteger el contenido ante posibles pérdidas de datos.
- **Criterios de Aceptación:**
    - [ ] Existe un botón "Backup" junto a cada canción
    - [ ] Al crear backup, se muestra confirmación con el ID del respaldo
    - [ ] El backup aparece en la lista de respaldos
    - [ ] Los datos del backup son idénticos al original

### HU-04: Reproducir respaldo
**Como** administrador del sistema, **quiero** reproducir las copias de respaldo **para** verificar que los backups funcionan correctamente.
- **Criterios de Aceptación:**
    - [ ] Los respaldos se listan en una sección separada
    - [ ] Se puede reproducir cada backup individualmente
    - [ ] El audio del backup es idéntico al original
    - [ ] Se muestra información del backup (fecha, usuario)

### HU-05: Ver lista de canciones disponibles
**Como** cliente del bar, **quiero** ver una lista de todas las canciones disponibles **para** elegir qué música quiero escuchar.
- **Criterios de Aceptación:**
    - [ ] La lista muestra título y artista de cada canción
    - [ ] Las canciones se cargan automáticamente al abrir la página
    - [ ] La interfaz es clara y fácil de navegar
    - [ ] Se pueden ver al menos 10 canciones sin hacer scroll excesivo

### HU-06: Funcionamiento sin internet
**Como** dueño del bar, **quiero** que la rockola funcione sin conexión a internet **para** garantizar el servicio cuando haya problemas de red.
- **Criterios de Aceptación:**
    - [ ] Todas las canciones están almacenadas localmente
    - [ ] El sistema funciona con servidor local
    - [ ] No se requieren servicios externos para reproducir
    - [ ] La base de datos está en la misma máquina

### HU-07: Cargar canciones al sistema
**Como** administrador del sistema, **quiero** cargar nuevas canciones a la base de datos **para** ampliar el catálogo musical del bar.
- **Criterios de Aceptación:**
    - [ ] Se pueden subir archivos MP3 a la carpeta uploads
    - [ ] El script de carga procesa los archivos automáticamente
    - [ ] Se asigna título y artista a cada canción
    - [ ] Las canciones aparecen en la lista tras recargar

### HU-08: Iniciar sesión como administrador
**Como** administrador del sistema, **quiero** iniciar sesión con credenciales **para** acceder a funciones de administración.
- **Criterios de Aceptación:**
    - [ ] Existe formulario de login con usuario y contraseña
    - [ ] Las credenciales se validan contra el servidor
    - [ ] Se muestra mensaje de éxito o error
    - [ ] El rol del usuario se almacena para permisos

### HU-09: Ver versión del sistema
**Como** técnico de soporte, **quiero** consultar la versión instalada del sistema **para** identificar qué funcionalidades están disponibles.
- **Criterios de Aceptación:**
    - [ ] Existe endpoint /api/version
    - [ ] Retorna la versión en formato JSON
    - [ ] La versión sigue formato SemVer (X.Y.Z)
    - [ ] El archivo VERSION es la fuente de verdad

### HU-10: Interfaz táctil amigable
**Como** cliente del bar, **quiero** usar una interfaz con botones grandes y claros **para** operar la rockola fácilmente desde una pantalla táctil.
- **Criterios de Aceptación:**
    - [ ] Los botones son lo suficientemente grandes para táctil
    - [ ] Los colores tienen buen contraste
    - [ ] La interfaz es responsiva
    - [ ] No hay elementos difíciles de presionar

---

## 2. Casos de Uso

Se detallan las interacciones específicas entre los actores y el sistema.

### Diagrama de Actores y Casos de Uso

```mermaid
graph TD
    Cliente((Cliente)) --> CU01(Ver lista de canciones)
    Cliente --> CU02(Reproducir canción)
    Cliente --> CU05(Interfaz táctil amigable)
    
    DJ((DJ)) --> CU03(Ajustar velocidad)
    
    Admin((Admin)) --> CU04(Iniciar sesión)
    Admin --> CU06(Crear backup)
    Admin --> CU07(Ver lista backups)
    Admin --> CU08(Reproducir backup)
    Admin --> CU09(Eliminar backup)
    Admin --> CU10(Restaurar backup)
    Admin --> CU11(Cargar canciones)
    Admin --> CU12(Consultar versión)

     Sistema((Sistema)) --> CU13(Validar credenciales)
    Sistema --> CU14(Gestionar BD)
    Sistema --> CU15(Decodificar Base64)
```

### Especificación de Casos de Uso

#### CU-01: Ver lista de canciones
- **Actor:** Cliente
- **Descripción:** El usuario visualiza todas las canciones disponibles en la base de datos.
- **Flujo Principal:**
    1. Usuario accede a la página principal.
    2. Sistema consulta `/api/songs`.
    3. Sistema retorna JSON con id, title, artist.
    4. Interfaz muestra lista de canciones.

#### CU-02: Reproducir canción
- **Actor:** Cliente
- **Descripción:** El usuario inicia la reproducción de una canción seleccionada.
- **Flujo Principal:**
    1. Usuario hace clic en "Play".
    2. Sistema solicita `/play/<id>`.
    3. Servidor busca y retorna stream de audio.
    4. Reproductor inicia reproducción.

#### CU-03: Ajustar velocidad de reproducción
- **Actor:** DJ
- **Descripción:** El usuario modifica la velocidad de reproducción del audio actual.
- **Flujo Principal:**
    1. Usuario mueve control deslizante (0.5x - 2.0x).
    2. Sistema aplica `playbackRate` al elemento audio.

#### CU-04: Iniciar sesión
- **Actor:** Administrador
- **Descripción:** El usuario se autentica en el sistema para acceder a funciones privilegiadas.
- **Flujo Principal:**
    1. Usuario ingresa credenciales.
    2. Sistema valida contra variables de entorno.
    3. Sistema retorna token/rol.
    4. Interfaz habilita funciones de admin.

#### CU-05: Crear backup de canción
- **Actor:** Administrador
- **Descripción:** Se genera una copia de seguridad de una canción específica.
- **Flujo Principal:**
    1. Usuario hace clic en "Backup".
    2. Sistema envía POST a `/api/backup/<id>`.
    3. Servidor duplica registro en `songs_backup`.
    4. Sistema confirma creación exitosa.

#### CU-06: Ver lista de backups
- **Actor:** Administrador
- **Descripción:** Se visualizan todos los respaldos existentes.
- **Flujo Principal:**
    1. Usuario accede a sección de backups.
    2. Sistema consulta `/api/songs_backup`.
    3. Servidor retorna lista ordenada por fecha.

#### CU-07: Reproducir backup
- **Actor:** Administrador
- **Descripción:** Se reproduce una copia de seguridad para verificación.
- **Flujo Principal:**
    1. Usuario hace clic en "Play" de un backup.
    2. Sistema solicita `/play_backup/<id>`.
    3. Servidor entrega stream de audio del backup.

#### CU-10: Cargar canciones desde archivos
- **Actor:** Administrador
- **Descripción:** Se procesan archivos locales para insertarlos en la base de datos.
- **Flujo Principal:**
    1. Admin coloca archivos en `uploads/`.
    2. Ejecuta script `upload_to_db.py`.
    3. Script lee archivos y los inserta en `songs`.

#### CU-11: Consultar versión del sistema
- **Actor:** Técnico/Admin
- **Descripción:** Se obtiene la versión actual del software.
- **Flujo Principal:**
    1. Usuario consulta `/api/version`.
    2. Servidor lee archivo `VERSION`.
    3. Retorna JSON `{"version": "1.0.0"}`.

---

## 3. Diagrama Entidad-Relación

Estructura de la base de datos `broken_tunes`.

```mermaid
erDiagram
    SONGS {
        int id PK "AUTO_INCREMENT"
        varchar title "NOT NULL"
        varchar artist "NOT NULL"
        longblob mp3_data "NULL"
        datetime created_at "DEFAULT CURRENT_TIMESTAMP"
    }
    
    SONGS_BACKUP {
        int id PK "AUTO_INCREMENT"
        int original_song_id FK "NOT NULL"
        varchar title "NOT NULL"
        varchar artist "NOT NULL"
        longblob mp3_data "NULL"
        text backup_note "NULL"
        varchar backed_up_by "DEFAULT 'system'"
        datetime backed_up_at "DEFAULT CURRENT_TIMESTAMP"
    }
    
    SONGS ||--o{ SONGS_BACKUP : "tiene backups"
```

### Descripción de Entidades

#### Entidad: SONGS
Almacena las canciones principales del sistema.
- **id**: Identificador único.
- **title**: Título de la canción.
- **artist**: Artista o banda.
- **mp3_data**: Archivo de audio en formato binario (LONGBLOB).
- **created_at**: Fecha de creación del registro.

#### Entidad: SONGS_BACKUP
Almacena las copias de seguridad de las canciones.
- **id**: Identificador único del backup.
- **original_song_id**: Referencia a la canción original (Foreign Key).
- **title, artist, mp3_data**: Copia exacta de los datos originales.
- **backup_note**: Nota opcional sobre el respaldo.
- **backed_up_by**: Usuario que realizó el respaldo.
- **backed_up_at**: Fecha y hora del respaldo.

### Relaciones
- **Uno a Muchos (1:N):** Una canción puede tener múltiples respaldos, pero cada respaldo pertenece a una sola canción original.

---

**Bootcamp de Mantenimiento de Software**  
**Universidad Politécnica de Chiapas**  
**Enero - Abril 2026**
