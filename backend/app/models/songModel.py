# backend/app/models/songModel.py
# Modelo: song — SQLAlchemy (camelCase)

from backend.app import db
from datetime import datetime


class Song(db.Model):
    __tablename__ = 'song'

    id         = db.Column(db.Integer, primary_key=True, autoincrement=True)
    title      = db.Column(db.String(255), nullable=False)
    artist     = db.Column(db.String(255), nullable=False)
    ftpPath    = db.Column(db.String(500), nullable=False)
    fileSizeKb = db.Column(db.Integer, nullable=True)
    createdAt  = db.Column(db.DateTime, default=datetime.utcnow)

    # Relación inversa con listSongDetail
    lists = db.relationship('ListSongDetail', backref='song', cascade='all, delete-orphan', lazy=True)

    def toDict(self):
        return {
            'id':         self.id,
            'title':      self.title,
            'artist':     self.artist,
            'ftpPath':    self.ftpPath,
            'fileSizeKb': self.fileSizeKb,
            'createdAt':  self.createdAt.isoformat() if self.createdAt else None
        }
