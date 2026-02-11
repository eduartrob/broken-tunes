import os

import mysql.connector
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

# --- CONFIGURACIÓN ---
DB_CONFIG = {
    'host': os.getenv('DB_HOST', '127.0.0.1'),
    'user': os.getenv('DB_USER', 'eduartrob'),
    'password': os.getenv('DB_PASSWORD', 'eduartrob'),
    'database': os.getenv('DB_NAME', 'broken_tunes')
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
        conn_init = mysql.connector.connect(
            host='127.0.0.1', 
            user=DB_CONFIG['user'], 
            password=DB_CONFIG['password']
        )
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
            
            # Detectar si es backup por el nombre del archivo
            is_backup = 'backup' in f.lower()
            
            # Detectar si el archivo es Base64 o binario
            import base64
            decoded = None
            is_base64 = False
            
            # Verificar si es Base64: debe ser texto ASCII y decodificable
            try:
                # Si es Base64, debe ser texto ASCII
                text_data = data.decode('ascii')
                # Intentar decodificar
                decoded = base64.b64decode(text_data)
                is_base64 = True
                print(f"   📝 {f} es Base64, decodificado correctamente")
            except (UnicodeDecodeError, Exception):
                # No es Base64, es binario directo - RECHAZAR
                print(f"   ❌ {f} es MP3 binario - RECHAZADO (solo se aceptan archivos Base64)")
                continue
            
            # Validar que se decodificó correctamente
            if not is_base64 or decoded is None:
                print(f"   ❌ Error: {f} no pudo ser procesado")
                continue
            
            if is_backup:
                q = ("INSERT INTO songs_backup (original_song_id, title, artist, mp3_data, backup_note, backed_up_by, backed_up_at) "
                     "VALUES (%s, %s, %s, %s, %s, %s, NOW())")
                cur.execute(q, (None, f, 'uploader', decoded, 'uploaded backup file', 'upload_to_db'))
            else:
                # Extraer título y artista del nombre del archivo
                title = f.replace('.mp3', '').replace('.txt', '').replace('_', ' ')
                artist = 'Unknown Artist'
                
                # Verificar si ya existe una canción con el mismo título y artista
                cur.execute("SELECT id FROM songs WHERE title = %s AND artist = %s", (title, artist))
                existing = cur.fetchone()
                
                if existing:
                    print(f"   ⚠️  {f} ya existe en la base de datos (ID: {existing[0]}) - OMITIDO")
                    continue
                
                cur.execute("INSERT INTO songs (title, artist, mp3_data) VALUES (%s, %s, %s)",
                            (title, artist, decoded))
            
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