# backend/app/routes/listSongRoutes.py
# Rutas: /api/lists (listas de canciones por usuario)

from flask import Blueprint

listSongBp = Blueprint('lists', __name__, url_prefix='/api/lists')

@listSongBp.route('/', methods=['GET'])
def getLists():
    pass  # TODO: implementar — listas del usuario autenticado

@listSongBp.route('/', methods=['POST'])
def createList():
    pass  # TODO: implementar

@listSongBp.route('/<int:listId>', methods=['DELETE'])
def deleteList(listId):
    pass  # TODO: implementar — no permitir borrar listas default

@listSongBp.route('/<int:listId>/songs', methods=['POST'])
def addSongToList(listId):
    pass  # TODO: implementar

@listSongBp.route('/<int:listId>/songs/<int:songId>', methods=['DELETE'])
def removeSongFromList(listId, songId):
    pass  # TODO: implementar
