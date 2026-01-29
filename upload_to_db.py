import os
import base64
import mysql.connector
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

# --- CONFIGURACIÓN ---
DB_CONFIG = {
    'host': '127.0.0.1',
    'user': 'root',
    'password': 'Zarate123',
    'database': 'broken_tunes' # Nos conectamos directo a la base si existe
}

# Validar que las variables críticas existan
if not DB_CONFIG['user'] or not DB_CONFIG['password']:
    raise ValueError("ERROR: Configura DB_USER y DB_PASSWORD en .env")

UPLOAD_DIR = 'uploads'

def main():
    print("--- REPARACIÓN Y CARGA DE DATOS ---")
    
    # 1. CONEXIÓN Y CREACIÓN DE BASE DE DATOS
    try:
        # Primero conectamos sin base de datos para crearla si falta
        conn_init = mysql.connector.connect(host='127.0.0.1', user='root', password='Zarate123')
        cur_init = conn_init.cursor()
        cur_init.execute("CREATE DATABASE IF NOT EXISTS broken_tunes")
        cur_init.close()
        conn_init.close()
        
        # Ahora sí conectamos a la base correcta
        conn = mysql.connector.connect(**DB_CONFIG)
        cur = conn.cursor()
        print("✅ Conexión establecida.")
        
    except mysql.connector.Error as err:
        print(f"❌ Error crítico de conexión: {err}")
        return

    # 2. CREACIÓN DE TABLAS (Manual para evitar errores de lectura)
    print("2. Creando tablas...")
    try:
        # Tabla para backups
        cur.execute("""
            CREATE TABLE IF NOT EXISTS songs_backup (
                id INT AUTO_INCREMENT PRIMARY KEY,
                original_song_id INT,
                title VARCHAR(255),
                artist VARCHAR(255),
                mp3_data LONGBLOB,
                backup_note TEXT,
                backed_up_by VARCHAR(100),
                backed_up_at DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        # Tabla para índice de archivos
        cur.execute("""
            CREATE TABLE IF NOT EXISTS file_index (
                id INT AUTO_INCREMENT PRIMARY KEY,
                song_id INT,
                file_path VARCHAR(255),
                mp3_data LONGBLOB,
                note TEXT
            )
        """)
        
        # Tabla de usuarios (por si acaso la app la pide)
        cur.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INT AUTO_INCREMENT PRIMARY KEY,
                username VARCHAR(50),
                password VARCHAR(50),
                role VARCHAR(20)
            )
        """)
        # Insertamos usuario admin si no existe
        cur.execute("INSERT IGNORE INTO users (id, username, password, role) VALUES (1, 'admin', 'admin123', 'admin')")
        
        print("✅ Tablas verificadas.")
        
    except Exception as e:
        print(f"⚠️ Error creando tablas: {e}")

    # 3. SUBIDA DE ARCHIVOS
    print("3. Subiendo canciones...")
    if not os.path.isdir(UPLOAD_DIR):
        print(f"❌ No existe la carpeta {UPLOAD_DIR}")
        return

    files = os.listdir(UPLOAD_DIR)
    count = 0
    for f in files:
        path = os.path.join(UPLOAD_DIR, f)
        if os.path.isdir(path): continue
        
        try:
            with open(path, 'rb') as fh:
                data = fh.read()
            
            # Decodificar base64 si es necesario
            decoded = None
            try:
                decoded = base64.b64decode(data)
            except Exception:
                decoded = data
            
            
            if is_backup:
                q = ("INSERT INTO songs_backup (original_song_id, title, artist, mp3_data, backup_note, backed_up_by, backed_up_at) "
                     "VALUES (%s, %s, %s, %s, %s, %s, NOW())")
                cur.execute(q, (None, f, 'uploader', decoded, 'uploaded backup file', 'upload_to_db'))
            else:
                cur.execute("INSERT INTO file_index (song_id, file_path, mp3_data, note) VALUES (%s, %s, %s, %s)",
                            (None, path, decoded, 'uploaded via upload_to_db.py'))
            
            conn.commit()
            count += 1
            print(f"   -> Subido: {f}")
        except Exception as e:
            print(f"   ❌ Error con {f}: {e}")

    cur.close()
    conn.close()
    print(f"\n✅ ¡LISTO! {count} archivos procesados. Ya puedes ir a la web.")

if __name__ == '__main__':
    main()