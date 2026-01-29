# server_old.py
# Versión anterior del servidor, conservada por compatibilidad (VERSIÓN SEGURA)

from flask import Flask, send_file, abort
import mysql.connector
import os
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

app = Flask(__name__)

DB = {
    'host': os.getenv('DB_HOST', '127.0.0.1'),
    'user': os.getenv('DB_USER'),
    'password': os.getenv('DB_PASSWORD'),
    'database': os.getenv('DB_NAME', 'broken_tunes')
}

# Validar que las variables críticas existan
if not DB['user'] or not DB['password']:
    raise ValueError("⚠️ ERROR: Configura DB_USER y DB_PASSWORD en .env")

def conn():
    return mysql.connector.connect(**DB)

@app.route('/old/play/<int:sid>')
def old_play(sid):
    c = conn()
    cur = c.cursor()
    # CORREGIDO: SQL Injection vulnerability fixed
    cur.execute("SELECT id, title, artist, mp3_data FROM songs WHERE id = %s", (sid,))
    r = cur.fetchone()
    cur.close()
    c.close()
    if not r:
        abort(404)
    filename = f"/tmp/old_song_{r[0]}.mp3"
    try:
        with open(filename, 'wb') as f:
            try:
                f.write(bytes(r[3]))
            except Exception:
                f.write(r[3])
        return send_file(filename, mimetype='audio/mpeg', as_attachment=False)
    except Exception as e:
        return f"Error: {str(e)}", 500

if __name__ == '__main__':
    debug_mode = os.getenv('FLASK_DEBUG', 'False').lower() == 'true'
    app.run(port=5050, debug=debug_mode)