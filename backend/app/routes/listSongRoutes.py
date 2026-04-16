# backend/app/routes/listSongRoutes.py
# Rutas: /api/lists (listas de canciones por usuario)

from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.controllers.listSongController import ListSongController
from app import cache

listSongBp = Blueprint('lists', __name__, url_prefix='/api/lists')

@listSongBp.route('/', methods=['GET'])
@jwt_required()
@cache.cached(timeout=60, query_string=True)
def getLists():
    userId = get_jwt_identity()
    response, status = ListSongController.getUserLists(userId)
    return jsonify(response), status

@listSongBp.route('/<int:listId>', methods=['GET'])
@jwt_required()
def getListDetails(listId):
    userId = get_jwt_identity()
    response, status = ListSongController.getListDetails(listId, userId)
    return jsonify(response), status

@listSongBp.route('/', methods=['POST'])
@jwt_required()
def createList():
    userId = get_jwt_identity()
    data = request.get_json()
    response, status = ListSongController.createList(userId, name)
    cache.clear() # Invalidar caché para mostrar la nueva lista
    return jsonify(response), status

@listSongBp.route('/<int:listId>', methods=['DELETE'])
@jwt_required()
def deleteList(listId):
    response, status = ListSongController.deleteList(listId, userId)
    cache.clear() # Invalidar caché para reflejar la eliminación
    return jsonify(response), status

@listSongBp.route('/<int:listId>/songs', methods=['POST'])
@jwt_required()
def addSongToList(listId):
    userId = get_jwt_identity()
    data = request.get_json()
    songId = data.get('songId')
    response, status = ListSongController.addSongToList(listId, songId, userId)
    cache.clear() # Reflejar cambios en la lista
    return jsonify(response), status

@listSongBp.route('/<int:listId>/songs/<int:songId>', methods=['DELETE'])
@jwt_required()
def removeSongFromList(listId, songId):
    response, status = ListSongController.removeSongFromList(listId, songId, userId)
    cache.clear() # Reflejar cambios en la lista
    return jsonify(response), status
