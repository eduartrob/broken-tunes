# backend/app/services/ftpService.py
# Cliente FTP para subir, eliminar y leer archivos en vsftpd (Docker).

import os
from io import BytesIO
from ftplib import FTP


class FtpService:
    """
    Servicio para operaciones FTP. Conecta con vsftpd usando config (host, user, pass, base dir).
    Uso: upload(fileObj, remotePath), delete(remotePath), getFile(remotePath).
    """

    def __init__(self, host, user, password, baseDir='/songs'):
        self.host = host
        self.user = user
        self.password = password
        self.baseDir = baseDir.rstrip('/') or 'songs'

    def _connect(self):
        ftp = FTP()
        ftp.connect(self.host, 21, timeout=10)
        ftp.login(self.user, self.password)
        ftp.set_pasv(True)
        self._ensureDir(ftp, self.baseDir)
        ftp.cwd(self.baseDir)
        return ftp

    def _ensureDir(self, ftp, path):
        parts = [p for p in path.strip('/').split('/') if p]
        for part in parts:
            try:
                ftp.cwd(part)
            except Exception:
                try:
                    ftp.mkd(part)
                    ftp.cwd(part)
                except Exception:
                    pass

    def upload(self, fileData, remoteFileName):
        """
        Sube un archivo al FTP. fileData: bytes o file-like. remoteFileName: nombre en el servidor.
        Returns: ruta relativa guardada (baseDir/remoteFileName) para guardar en BD.
        """
        ftp = self._connect()
        try:
            if isinstance(fileData, bytes):
                data = BytesIO(fileData)
            else:
                data = fileData
            ftp.storbinary('STOR ' + remoteFileName, data)
            return f"{self.baseDir}/{remoteFileName}"
        finally:
            ftp.quit()

    def delete(self, remotePath):
        """Elimina un archivo en el FTP. remotePath: ej. songs/abc.mp3"""
        ftp = self._connect()
        try:
            name = os.path.basename(remotePath)
            try:
                ftp.delete(name)
            except Exception:
                pass
        finally:
            ftp.quit()

    def getFile(self, remotePath):
        """Devuelve el contenido del archivo como bytes. remotePath: ej. songs/abc.mp3"""
        ftp = self._connect()
        try:
            name = os.path.basename(remotePath)
            bio = BytesIO()
            ftp.retrbinary('RETR ' + name, bio.write)
            bio.seek(0)
            return bio.read()
        finally:
            ftp.quit()
