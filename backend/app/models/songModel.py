# backend/app/models/songModel.py
# Modelo: song — CRUD de canciones (camelCase)
# Tablas: song

class SongModel:
    """
    Operaciones de base de datos para la tabla song.
    El archivo MP3 se almacena en el servidor FTP.
    Aquí solo se guardan metadatos + ftpPath.
    Convención: camelCase para nombres de métodos y variables.
    """

    def __init__(self, db):
        self.db = db

    def getAllSongs(self):
        pass  # TODO: implementar

    def getSongById(self, songId):
        pass  # TODO: implementar

    def createSong(self, title, artist, ftpPath, fileSizeKb=None):
        pass  # TODO: implementar

    def deleteSong(self, songId):
        pass  # TODO: implementar
