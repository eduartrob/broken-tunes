# backend/app/routes/songRoutes.py
# Rutas: /api/songs (listar, subir, borrar, stream)

from flask import Blueprint, request, jsonify, Response, current_app
from app import db, cache
from app.models.songModel import Song
from app.controllers.songController import SongController
from app.services.ftpService import FtpService

songBp = Blueprint('songs', __name__, url_prefix='/api/songs')


def getSongController():
    cfg = current_app.config
    ftp = FtpService(
        host=cfg['FTP_HOST'],
        user=cfg['FTP_USER'],
        password=cfg['FTP_PASS'],
        baseDir=cfg.get('FTP_DIR', '/songs')
    )
    return SongController(Song, db, ftp)


@songBp.route('/', methods=['GET'])
@cache.cached(timeout=60)
def getAllSongs():
    try:
        ctrl = getSongController()
        songs = ctrl.getAllSongs()
        return jsonify(songs), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@songBp.route('/', methods=['POST'])
def uploadSong():
    if 'file' not in request.files:
        return jsonify({'error': 'No se envió el archivo'}), 400
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'Nombre de archivo vacío'}), 400
    title = request.form.get('title', '').strip() or request.args.get('title', '')
    artist = request.form.get('artist', '').strip() or request.args.get('artist', '')
    try:
        ctrl = getSongController()
        fileData = file.read()
        song = ctrl.uploadSong(title, artist, fileData, file.filename)
        cache.clear() # Invalidar caché para reflejar la nueva canción
        return jsonify(song), 201
    except ValueError as e:
        return jsonify({'error': str(e)}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@songBp.route('/<int:songId>', methods=['DELETE'])
def deleteSong(songId):
    try:
        ctrl = getSongController()
        ctrl.deleteSong(songId)
        cache.clear() # Invalidar caché para reflejar la eliminación
        return jsonify({'message': 'Canción eliminada'}), 200
    except LookupError as e:
        return jsonify({'error': str(e)}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@songBp.route('/<int:songId>/play', methods=['GET'])
def streamSong(songId):
    try:
        ctrl = getSongController()
        data, contentType = ctrl.streamSong(songId)
        return Response(data, mimetype=contentType)
    except LookupError as e:
        return jsonify({'error': str(e)}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500
