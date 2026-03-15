# backend/app/routes/songRoutes.py
# Rutas: /api/songs (listar, subir, borrar, stream)

from flask import Blueprint

songBp = Blueprint('songs', __name__, url_prefix='/api/songs')

@songBp.route('/', methods=['GET'])
def getAllSongs():
    pass  # TODO: implementar

@songBp.route('/', methods=['POST'])
def uploadSong():
    pass  # TODO: implementar — subir a FTP + guardar en BD

@songBp.route('/<int:songId>', methods=['DELETE'])
def deleteSong(songId):
    pass  # TODO: implementar — borrar de BD y FTP

@songBp.route('/<int:songId>/play', methods=['GET'])
def streamSong(songId):
    pass  # TODO: implementar — stream desde FTP
