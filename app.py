
# app.py
# Servidor Flask para BROKEN TUNES (implementación segura)
from flask import Flask, jsonify, Response, send_from_directory, request, abort
import mysql.connector
import os
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

import os
import os  # <--- Agregado

app = Flask(__name__, static_folder='.', static_url_path='')
app.config['SECRET_KEY'] = os.getenv('FLASK_SECRET_KEY', 'fallback-key-change-me')

# Leer versión desde archivo VERSION
_version_file = os.path.join(os.path.dirname(__file__), 'VERSION')
with open(_version_file, 'r') as f:
    __version__ = f.read().strip()

# Configuración de base de datos desde variables de entorno
DB_CONFIG = {
    'host': os.getenv('DB_HOST', '127.0.0.1'),
    'user': os.getenv('DB_USER'),
    'password': os.getenv('DB_PASSWORD'),
    'database': os.getenv('DB_NAME', 'broken_tunes')
}

# Validar que las variables críticas existan
if not DB_CONFIG['user'] or not DB_CONFIG['password']:
    raise ValueError("⚠️ ERROR: DB_USER y DB_PASSWORD deben estar definidos en .env")

def get_db():
    conn = mysql.connector.connect(**DB_CONFIG)
    return conn

@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

@app.route('/api/version')
def api_version():
    return jsonify({'version': __version__})

@app.route('/api/songs')
def api_songs():
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT id, title, artist FROM songs")
    rows = cur.fetchall()
    result = []
    for r in rows:
        result.append({'id': r[0], 'title': r[1], 'artist': r[2]})
    cur.close()
    conn.close()
    return jsonify(result)

@app.route('/api/songs_backup')
def api_songs_backup():
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT id, original_song_id, title, artist, backup_note, backed_up_by, backed_up_at FROM songs_backup ORDER BY backed_up_at DESC")
    rows = cur.fetchall()
    out = []
    for r in rows:
        out.append({
            'id': r[0],
            'original_song_id': r[1],
            'title': r[2],
            'artist': r[3],
            'backup_note': r[4],
            'backed_up_by': r[5],
            'backed_up_at': r[6].isoformat() if hasattr(r[6], 'isoformat') else r[6]
        })
    cur.close()
    conn.close()
    return jsonify(out)

@app.route('/api/backup/delete/<int:backup_id>', methods=['POST'])
def api_delete_backup(backup_id):
    conn = get_db()
    cur = conn.cursor()
    # Verificamos si existe (opcional, pero recomendado)
    cur.execute("SELECT id FROM songs_backup WHERE id = %s", (backup_id,))
    if not cur.fetchone():
        cur.close()
        conn.close()
        return jsonify({'ok': False, 'error': 'Backup not found'}), 404

    # Ejecutamos el borrado
    cur.execute("DELETE FROM songs_backup WHERE id = %s", (backup_id,))
    conn.commit()
    cur.close()
    conn.close()
    return jsonify({'ok': True, 'message': 'Backup deleted'})

@app.route('/api/backup/restore/<int:backup_id>', methods=['POST'])
def api_restore_backup(backup_id):
    conn = get_db()
    cur = conn.cursor()
    
    # 1. Obtenemos los datos del backup
    cur.execute("SELECT original_song_id, title, artist, mp3_data FROM songs_backup WHERE id = %s", (backup_id,))
    row = cur.fetchone()
    
    if not row:
        cur.close()
        conn.close()
        return jsonify({'ok': False, 'error': 'Backup not found'}), 404
        
    original_id, title, artist, mp3_blob = row[0], row[1], row[2], row[3]
    
    # Convertimos blob a bytes si es necesario (igual que en tu codigo actual)
    try:
        mp3_bytes = bytes(mp3_blob)
    except Exception:
        mp3_bytes = mp3_blob

    # 2. Restauramos en la tabla original 'songs'
    if original_id is None:
        # Si no hay original_song_id, insertamos como nueva canción
        insert_q = "INSERT INTO songs (title, artist, mp3_data) VALUES (%s, %s, %s)"
        cur.execute(insert_q, (title, artist, mp3_bytes))
        new_song_id = cur.lastrowid
        
        # Actualizamos el backup para que apunte a la nueva canción
        cur.execute("UPDATE songs_backup SET original_song_id = %s WHERE id = %s", (new_song_id, backup_id))
        
        conn.commit()
        cur.close()
        conn.close()
        return jsonify({'ok': True, 'message': 'Backup restored as new song', 'song_id': new_song_id})
    else:
        # Actualizamos la canción original con los datos guardados en el backup
        update_q = "UPDATE songs SET title = %s, artist = %s, mp3_data = %s WHERE id = %s"
        cur.execute(update_q, (title, artist, mp3_bytes, original_id))
        
        # Verificamos si se actualizó algo (por si la canción original fue borrada)
        if cur.rowcount == 0:
            # La canción original ya no existe, insertamos como nueva
            insert_q = "INSERT INTO songs (title, artist, mp3_data) VALUES (%s, %s, %s)"
            cur.execute(insert_q, (title, artist, mp3_bytes))
            new_song_id = cur.lastrowid
            
            # Actualizamos el backup para que apunte a la nueva canción
            cur.execute("UPDATE songs_backup SET original_song_id = %s WHERE id = %s", (new_song_id, backup_id))
            
            conn.commit()
            cur.close()
            conn.close()
            return jsonify({'ok': True, 'message': 'Original song not found, restored as new song', 'song_id': new_song_id})

    conn.commit()
    cur.close()
    conn.close()
    return jsonify({'ok': True, 'message': 'Backup restored successfully'})

@app.route('/api/backup/<int:song_id>', methods=['POST'])
def api_backup_song(song_id):
    backed_by = request.form.get('backed_by', 'web-ui')
    note = request.form.get('note', 'manual backup')
    conn = get_db()
    cur = conn.cursor()
    # CORREGIDO: Usar consulta parametrizada (previene SQL injection)
    cur.execute("SELECT id, title, artist, mp3_data FROM songs WHERE id = %s", (song_id,))
    row = cur.fetchone()
    if not row:
        cur.close()
        conn.close()
        return jsonify({'ok': False, 'error': 'song not found'}), 404
    original_id, title, artist, mp3_blob = row[0], row[1], row[2], row[3]
    try:
        mp3_bytes = bytes(mp3_blob)
    except Exception:
        mp3_bytes = mp3_blob
    insert_q = ("INSERT INTO songs_backup (original_song_id, title, artist, mp3_data, backup_note, backed_up_by, backed_up_at) "
                "VALUES (%s, %s, %s, %s, %s, %s, NOW())")
    cur.execute(insert_q, (original_id, title, artist, mp3_bytes, note, backed_by))
    conn.commit()
    backup_id = cur.lastrowid
    cur.close()
    conn.close()
    return jsonify({'ok': True, 'backup_id': backup_id})

@app.route('/play/<int:id>')
def play_song(id):
    conn = get_db()
    cur = conn.cursor()
    # CORREGIDO: SQL Injection vulnerability fixed
    cur.execute("SELECT id, title, artist, mp3_data FROM songs WHERE id = %s", (id,))
    row = cur.fetchone()
    if not row:
        cur.close()
        conn.close()
        abort(404)
        
    mp3_blob = row[3]
    try:
        data = bytes(mp3_blob)
    except Exception:
        data = mp3_blob
        
    cur.close()
    conn.close()
    
    # Asegúrate que row[1] sea el título. Si tu tabla cambia, ajusta el índice.
    return Response(data, mimetype='audio/mpeg',
                    headers={"Content-Disposition": f"inline; filename=\"{row[1]}.mp3\""})

@app.route('/play_backup/<int:backup_id>')
def play_backup(backup_id):
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT id, title, artist, mp3_data FROM songs_backup WHERE id = %s", (backup_id,))
    row = cur.fetchone()
    if not row:
        cur.close()
        conn.close()
        abort(404)
    try:
        data = bytes(row[3])
    except Exception:
        data = row[3]
    cur.close()
    conn.close()
    return Response(data, mimetype='audio/mpeg',
                    headers={"Content-Disposition": f"inline; filename=\"{row[1]}_backup.mp3\""})


if __name__ == '__main__':
    debug_mode = os.getenv('FLASK_DEBUG', 'False').lower() == 'true'
    app.run(host='0.0.0.0', port=5000, debug=debug_mode)