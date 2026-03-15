# backend/app/models/listSongModel.py
# Modelo: listSong + listSongDetail — CRUD de listas de canciones (camelCase)
# Tablas: listSong, listSongDetail

class ListSongModel:
    """
    Operaciones de base de datos para listSong y listSongDetail.
    Al crear un usuario se generan 2 listas default:
        - "Todas las canciones" (isDefault=True)
        - "Favoritas" (isDefault=True)
    Convención: camelCase para nombres de métodos y variables.
    """

    def __init__(self, db):
        self.db = db

    def createDefaultLists(self, userId):
        with self.db.cursor() as cur:
            cur.execute(
                "INSERT INTO listSong (userId, name, isDefault) VALUES (%s, %s, %s), (%s, %s, %s)",
                (userId, "Todas las canciones", True, userId, "Favoritas", True)
            )
            self.db.commit()

    def getListsByUser(self, userId):
        pass  # TODO: implementar

    def createList(self, userId, name):
        pass  # TODO: implementar

    def deleteList(self, listId):
        pass  # TODO: implementar

    def addSongToList(self, listId, songId):
        pass  # TODO: implementar

    def removeSongFromList(self, listId, songId):
        pass  # TODO: implementar

    def getSongsInList(self, listId):
        pass  # TODO: implementar
