# backend/app/controllers/songController.py
# Controller: Song — lógica de negocio para canciones (camelCase)

class SongController:
    """
    Lógica de negocio para canciones.
    Interactúa con songModel (BD) y ftpClient (servidor FTP).
    Convención: camelCase.
    """

    def __init__(self, songModel, ftpClient):
        self.songModel = songModel
        self.ftpClient = ftpClient

    def getAllSongs(self):
        pass  # TODO: implementar

    def uploadSong(self, title, artist, fileData, fileName):
        pass  # TODO: subir a FTP, guardar metadatos en BD

    def deleteSong(self, songId):
        pass  # TODO: borrar de BD y de FTP

    def streamSong(self, songId):
        pass  # TODO: obtener ftpPath y hacer stream
