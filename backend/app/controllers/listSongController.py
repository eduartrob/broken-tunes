# backend/app/controllers/listSongController.py
# Controller: ListSong — gestión de listas (camelCase)

from backend.app import db
from backend.app.models.listSongModel import ListSong, ListSongDetail
from backend.app.models.songModel import Song

class ListSongController:
    """
    Controlador para la gestión de listas de reproducción.
    """

    @staticmethod
    def getUserLists(userId):
        lists = ListSong.query.filter_by(userId=userId).all()
        return [l.toDict() for l in lists], 200

    @staticmethod
    def getListDetails(listId, userId):
        playlist = ListSong.query.filter_by(id=listId, userId=userId).first()
        if not playlist:
            return {"error": "Lista no encontrada"}, 404
        
        # Obtener las canciones de esta lista
        song_details = []
        for detail in playlist.songs:
            song_details.append(detail.song.toDict())
            
        result = playlist.toDict()
        result['songs'] = song_details
        return result, 200

    @staticmethod
    def createList(userId, name):
        if not name:
            return {"error": "El nombre de la lista es requerido"}, 400
            
        new_list = ListSong(userId=userId, name=name, isDefault=False)
        db.session.add(new_list)
        db.session.commit()
        return new_list.toDict(), 201

    @staticmethod
    def deleteList(listId, userId):
        playlist = ListSong.query.filter_by(id=listId, userId=userId).first()
        if not playlist:
            return {"error": "Lista no encontrada"}, 404
            
        if playlist.isDefault:
            return {"error": "No se pueden eliminar las listas por defecto"}, 403
            
        db.session.delete(playlist)
        db.session.commit()
        return {"message": "Lista eliminada exitosamente"}, 200

    @staticmethod
    def addSongToList(listId, songId, userId):
        # Verificar que la lista pertenece al usuario
        playlist = ListSong.query.filter_by(id=listId, userId=userId).first()
        if not playlist:
            return {"error": "Lista no encontrada"}, 404
            
        # Verificar que la canción existe
        song = Song.query.get(songId)
        if not song:
            return {"error": "Canción no encontrada"}, 404
            
        # Verificar si ya está en la lista
        exists = ListSongDetail.query.filter_by(listSongId=listId, songId=songId).first()
        if exists:
            return {"message": "La canción ya está en la lista"}, 200
            
        # Agregar canción a la lista
        new_detail = ListSongDetail(listSongId=listId, songId=songId)
        db.session.add(new_detail)
        db.session.commit()
        return {"message": "Canción añadida a la lista"}, 201

    @staticmethod
    def removeSongFromList(listId, songId, userId):
        # Verificar que la lista pertenece al usuario
        playlist = ListSong.query.filter_by(id=listId, userId=userId).first()
        if not playlist:
            return {"error": "Lista no encontrada"}, 404
            
        # Buscar el registro de la relación
        detail = ListSongDetail.query.filter_by(listSongId=listId, songId=songId).first()
        if not detail:
            return {"error": "La canción no está en esta lista"}, 404
            
        db.session.delete(detail)
        db.session.commit()
        return {"message": "Canción eliminada de la lista"}, 200
