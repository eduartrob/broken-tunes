# backend/app/controllers/songController.py
# Controller: Song — lógica de negocio para canciones (camelCase)

# Extensiones de audio permitidas (validación estricta)
ALLOWED_EXTENSIONS = ('.mp3',)


def allowedFile(fileName):
    return fileName and any(fileName.lower().endswith(ext) for ext in ALLOWED_EXTENSIONS)


class SongController:
    """
    Lógica de negocio para canciones.
    Interactúa con songModel (BD) y ftpClient (servidor FTP).
    Convención: camelCase.
    """

    def __init__(self, songModel, db, ftpClient):
        self.songModel = songModel
        self.db = db
        self.ftpClient = ftpClient

    def getAllSongs(self):
        songs = self.db.session.query(self.songModel).order_by(self.songModel.id).all()
        return [s.toDict() for s in songs]

    def uploadSong(self, title, artist, fileData, fileName):
        """
        Sube el MP3 al FTP y guarda metadatos en BD.
        Raises ValueError si la extensión no está permitida.
        Returns: dict del song creado.
        """
        if not allowedFile(fileName):
            raise ValueError(f"Extensión no permitida. Solo: {', '.join(ALLOWED_EXTENSIONS)}")

        import uuid
        uniqueName = f"{uuid.uuid4().hex}{fileName[fileName.rfind('.'):]}"
        ftpPath = self.ftpClient.upload(fileData, uniqueName)
        fileSizeKb = len(fileData) // 1024 if isinstance(fileData, bytes) else 0

        song = self.songModel(
            title=title or 'Sin título',
            artist=artist or 'Desconocido',
            ftpPath=ftpPath,
            fileSizeKb=fileSizeKb
        )
        self.db.session.add(song)
        self.db.session.commit()
        return song.toDict()

    def deleteSong(self, songId):
        """
        Borra la canción de la BD y el archivo en el FTP.
        Returns: True si existía y se borró. Raises si no existe.
        """
        song = self.db.session.get(self.songModel, songId)
        if not song:
            raise LookupError(f"Canción con id {songId} no encontrada")
        self.ftpClient.delete(song.ftpPath)
        self.db.session.delete(song)
        self.db.session.commit()
        return True

    def getSongById(self, songId):
        return self.db.session.get(self.songModel, songId)

    def streamSong(self, songId):
        """Devuelve (bytes, contentType) del archivo en FTP para la canción."""
        song = self.db.session.get(self.songModel, songId)
        if not song:
            raise LookupError(f"Canción con id {songId} no encontrada")
        data = self.ftpClient.getFile(song.ftpPath)
        return data, 'audio/mpeg'
