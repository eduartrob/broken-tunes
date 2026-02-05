# upload_to_db.py
# Herramienta para subir archivos desde uploads/ a la base de datos (VERSIÓN SEGURA)

import os

import mysql.connector
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

DB_CONFIG = {
    'host': os.getenv('DB_HOST', '127.0.0.1'),
    'user': os.getenv('DB_USER', 'root'), 
    'password': os.getenv('DB_PASSWORD', ''),
    'database': os.getenv('DB_NAME', 'broken_tunes')
}

# Validar que las variables críticas existan
if not DB_CONFIG['user'] or not DB_CONFIG['password']:
    raise ValueError("ERROR: Configura DB_USER y DB_PASSWORD en .env")

UPLOAD_DIR = 'uploads'

def get_db():
    return mysql.connector.connect(**DB_CONFIG)

def main():
    if not os.path.isdir(UPLOAD_DIR):
        print("Crea la carpeta uploads/ y coloca archivos .b64 o .mp3 ahí.")
        return
    files = os.listdir(UPLOAD_DIR)
    conn = get_db()
    cur = conn.cursor()
    for f in files:
        path = os.path.join(UPLOAD_DIR, f)
        if os.path.isdir(path):
            continue
            
        # forzar solo el uso de archivos .mp3
        if not f.lower().endswith('.mp3'):
            print(f"Saltando archivo no MP3: {f}")
            continue

        print("Procesando", f)
        try:
            with open(path, 'rb') as fh:
                data = fh.read()
            
            # no se decodifica el archivo 
            decoded = data

            is_backup = 'backup' in f.lower()
            if is_backup:
                # Insertar directamente en songs_backup para simplificar restauraciones locales
                q = ("INSERT INTO songs_backup (original_song_id, title, artist, mp3_data, backup_note, backed_up_by, backed_up_at) "
                     "VALUES (%s, %s, %s, %s, %s, %s, NOW())")
                # Nombre de archivo usado para título/artist por conveniencia
                title = f
                artist = 'uploader'
                cur.execute(q, (None, title, artist, decoded, 'uploaded backup file', 'upload_to_db'))
                conn.commit()
                print("Insertado en songs_backup:", f)
            else:
                cur.execute("INSERT INTO file_index (song_id, file_path, mp3_data, note) VALUES (%s, %s, %s, %s)",
                            (None, path, decoded, 'uploaded via upload_to_db.py'))
                conn.commit()
                print("Insertado en file_index:", f)
        except Exception as e:
            print("Error procesando", f, ":", e)
    cur.close()
    conn.close()
    print("Hecho. Revisa las tablas file_index y songs_backup.")

if __name__ == '__main__':
    main()