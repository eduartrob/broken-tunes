# backend/app/controllers/listSongController.py
# Controller: ListSong — lógica de negocio para listas de canciones (camelCase)

class ListSongController:
    """
    Lógica de negocio para listas de canciones por usuario.
    Convención: camelCase.
    """

    def __init__(self, listSongModel):
        self.listSongModel = listSongModel

    def getListsByUser(self, userId):
        pass  # TODO: implementar

    def createList(self, userId, name):
        pass  # TODO: implementar

    def deleteList(self, listId):
        pass  # TODO: verificar que no sea lista default antes de borrar

    def addSongToList(self, listId, songId):
        pass  # TODO: implementar

    def removeSongFromList(self, listId, songId):
        pass  # TODO: implementar
