# Diagrama Entidad-Relación - Broken Tunes

## Información del Proyecto

| Campo | Valor |
|-------|-------|
| **Proyecto** | Broken Tunes |
| **Versión** | 2.0.0 |
| **Fecha** | 2026-02-19 |
| **Equipo** | Bootcamp Mantenimiento - Equipo F |
| **Base de Datos** | MySQL |
| **Nombre BD** | broken_tunes |

---

## Resumen del Modelo

| Tabla | Descripción |
|-------|-------------|
| `users` | Usuarios registrados — auth completa |
| `song` | Canciones (metadatos + ruta FTP) |
| `listSong` | Listas de canciones por usuario |
| `listSongDetail` | Relación N:M entre lista y canción |

> ⚠️ Las tablas `songs`, `songs_backup` y `file_index` fueron **eliminadas** en esta versión.

---

## Diagrama ER (Notación Mermaid)

```mermaid
erDiagram
    users {
        int id PK "AUTO_INCREMENT"
        varchar name "NOT NULL"
        varchar email "NOT NULL UNIQUE"
        varchar passwordHash "NOT NULL"
        varchar resetToken "NULL"
        datetime tokenExpiry "NULL"
        datetime createdAt "DEFAULT CURRENT_TIMESTAMP"
    }

    listSong {
        int id PK "AUTO_INCREMENT"
        int userId FK "NOT NULL"
        varchar name "NOT NULL"
        boolean isDefault "DEFAULT FALSE"
        datetime createdAt "DEFAULT CURRENT_TIMESTAMP"
    }

    listSongDetail {
        int listSongId FK "PK, NOT NULL"
        int songId FK "PK, NOT NULL"
    }

    song {
        int id PK "AUTO_INCREMENT"
        varchar title "NOT NULL"
        varchar artist "NOT NULL"
        varchar ftpPath "NOT NULL"
        int fileSizeKb "NULL"
        datetime createdAt "DEFAULT CURRENT_TIMESTAMP"
    }

    users ||--o{ listSong : "tiene listas"
    listSong ||--o{ listSongDetail : "contiene"
    song ||--o{ listSongDetail : "pertenece a"
```

---

## Diagrama ER (ASCII)

```
┌──────────────────────┐          ┌──────────────────────┐
│        users         │          │       listSong        │
├──────────────────────┤          ├──────────────────────┤
│ PK id   INT AI       │  1       │ PK id      INT AI    │
│    name VARCHAR(100) │──────── N│ FK userId  INT       │
│    email VARCHAR(255)│          │    name    VARCHAR   │
│    passwordHash      │          │    isDefault BOOLEAN │
│    resetToken        │          │    createdAt DATETIME│
│    tokenExpiry       │          └──────────┬───────────┘
│    createdAt         │                     │ 1
└──────────────────────┘                     │
                                             │ N
                               ┌─────────────┴───────────┐
                               │     listSongDetail       │
                               ├─────────────────────────┤
                               │ PK,FK listSongId INT    │
                               │ PK,FK songId     INT    │
                               └─────────────┬───────────┘
                                             │ N
                                             │ 1
                               ┌─────────────┴───────────┐
                               │          song            │
                               ├─────────────────────────┤
                               │ PK id       INT AI      │
                               │    title    VARCHAR(255)│
                               │    artist   VARCHAR(255)│
                               │    ftpPath  VARCHAR(500)│
                               │    fileSizeKb INT       │
                               │    createdAt DATETIME   │
                               └─────────────────────────┘
                                             │
                                    [FTP Server :21]
                                    /songs/archivo.mp3
```

---

## Relaciones

| Relación | Tipo | Cardinalidad | Detalle |
|----------|------|-------------|---------|
| users → listSong | 1:N | Un usuario tiene muchas listas | FK: `listSong.userId` |
| listSong ↔ song | N:M | Una lista tiene muchas canciones; una canción en muchas listas | Via `listSongDetail` |

### Listas default al registrarse
Al crear un nuevo usuario, el sistema crea automáticamente 2 listas con `isDefault = TRUE`:
- 🎵 **"Todas las canciones"** — recibe automáticamente cada canción subida
- ⭐ **"Favoritas"** — el usuario agrega canciones manualmente

---

## Descripción de Entidades

### `users`
| # | Columna | Tipo | Nulo | Default | Descripción |
|---|---------|------|------|---------|-------------|
| 1 | id | INT | NO | AI | ID único del usuario |
| 2 | name | VARCHAR(100) | NO | — | Nombre completo |
| 3 | email | VARCHAR(255) | NO | — | Email único (login) |
| 4 | passwordHash | VARCHAR(255) | NO | — | Contraseña hasheada (bcrypt) |
| 5 | resetToken | VARCHAR(255) | SÍ | NULL | Token temporal recuperar contraseña |
| 6 | tokenExpiry | DATETIME | SÍ | NULL | Expiración del token |
| 7 | createdAt | DATETIME | SÍ | NOW() | Fecha de registro |

### `song`
| # | Columna | Tipo | Nulo | Default | Descripción |
|---|---------|------|------|---------|-------------|
| 1 | id | INT | NO | AI | ID único de la canción |
| 2 | title | VARCHAR(255) | NO | — | Título de la canción |
| 3 | artist | VARCHAR(255) | NO | — | Artista o banda |
| 4 | ftpPath | VARCHAR(500) | NO | — | Ruta en el servidor FTP |
| 5 | fileSizeKb | INT | SÍ | NULL | Tamaño del archivo en KB |
| 6 | createdAt | DATETIME | SÍ | NOW() | Fecha de subida |

### `listSong`
| # | Columna | Tipo | Nulo | Default | Descripción |
|---|---------|------|------|---------|-------------|
| 1 | id | INT | NO | AI | ID único de la lista |
| 2 | userId | INT | NO | — | FK → users.id |
| 3 | name | VARCHAR(255) | NO | — | Nombre de la lista |
| 4 | isDefault | BOOLEAN | SÍ | FALSE | TRUE = lista creada automáticamente |
| 5 | createdAt | DATETIME | SÍ | NOW() | Fecha de creación |

### `listSongDetail`
| # | Columna | Tipo | Nulo | Default | Descripción |
|---|---------|------|------|---------|-------------|
| 1 | listSongId | INT | NO | — | FK → listSong.id (PK compuesta) |
| 2 | songId | INT | NO | — | FK → song.id (PK compuesta) |

---

## Script SQL de Creación

```sql
-- Crear base de datos
CREATE DATABASE IF NOT EXISTS broken_tunes;
USE broken_tunes;

-- Usuarios
CREATE TABLE users (
    id           INT AUTO_INCREMENT PRIMARY KEY,
    name         VARCHAR(100) NOT NULL,
    email        VARCHAR(255) NOT NULL UNIQUE,
    passwordHash VARCHAR(255) NOT NULL,
    resetToken   VARCHAR(255),
    tokenExpiry  DATETIME,
    createdAt    DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Canciones (metadatos + ruta FTP)
CREATE TABLE song (
    id         INT AUTO_INCREMENT PRIMARY KEY,
    title      VARCHAR(255) NOT NULL,
    artist     VARCHAR(255) NOT NULL,
    ftpPath    VARCHAR(500) NOT NULL,
    fileSizeKb INT,
    createdAt  DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Listas de canciones por usuario
CREATE TABLE listSong (
    id        INT AUTO_INCREMENT PRIMARY KEY,
    userId    INT NOT NULL,
    name      VARCHAR(255) NOT NULL,
    isDefault BOOLEAN DEFAULT FALSE,
    createdAt DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (userId) REFERENCES users(id) ON DELETE CASCADE
);

-- Relación N:M entre lista y canción
CREATE TABLE listSongDetail (
    listSongId INT NOT NULL,
    songId     INT NOT NULL,
    PRIMARY KEY (listSongId, songId),
    FOREIGN KEY (listSongId) REFERENCES listSong(id) ON DELETE CASCADE,
    FOREIGN KEY (songId)     REFERENCES song(id)     ON DELETE CASCADE
);

-- Índices
CREATE INDEX idx_song_title  ON song(title);
CREATE INDEX idx_song_artist ON song(artist);
CREATE INDEX idx_list_user   ON listSong(userId);
```

---

## Arquitectura del Sistema

```
┌────────────────────────────────────────────────────┐
│                  docker-compose                     │
│                                                    │
│  ┌──────────┐   ┌──────────┐   ┌───────────────┐  │
│  │  flask   │──▶│  mysql   │   │  ftp-server   │  │
│  │  :5000   │   │  :3306   │   │ (vsftpd) :21  │  │
│  └────┬─────┘   └──────────┘   └───────┬───────┘  │
│       │    sube/descarga MP3            │          │
│       └────────────────────────────────┘          │
│                                                    │
│  ┌──────────┐                                      │
│  │  nginx   │  (proxy reverso — solo entorno prod) │
│  │  :80     │                                      │
│  └──────────┘                                      │
└────────────────────────────────────────────────────┘
```

---

## Endpoints API REST (referencia para Frontend)

### Autenticación `/api/auth`
| Método | Ruta | Descripción |
|--------|------|-------------|
| POST | `/api/auth/register` | Registro de usuario |
| POST | `/api/auth/login` | Login → retorna token |
| POST | `/api/auth/logout` | Cerrar sesión |
| POST | `/api/auth/recover` | Solicitar recuperación de contraseña |
| POST | `/api/auth/reset` | Resetear contraseña con token |

### Canciones `/api/songs`
| Método | Ruta | Descripción |
|--------|------|-------------|
| GET | `/api/songs` | Listar todas las canciones |
| POST | `/api/songs` | Subir canción (→ FTP + BD) |
| DELETE | `/api/songs/:id` | Eliminar canción (BD + FTP) |
| GET | `/api/songs/:id/play` | Stream de audio desde FTP |

### Listas `/api/lists`
| Método | Ruta | Descripción |
|--------|------|-------------|
| GET | `/api/lists` | Obtener listas del usuario |
| POST | `/api/lists` | Crear nueva lista |
| DELETE | `/api/lists/:id` | Eliminar lista |
| POST | `/api/lists/:id/songs` | Agregar canción a lista |
| DELETE | `/api/lists/:id/songs/:songId` | Quitar canción de lista |

---

**Bootcamp de Mantenimiento de Software**
**Universidad Politécnica de Chiapas**
**Enero - Abril 2026**
