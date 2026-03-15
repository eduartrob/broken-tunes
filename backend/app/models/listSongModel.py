# backend/app/models/listSongModel.py
# Modelos: listSong y listSongDetail — SQLAlchemy (camelCase)

from backend.app import db
from datetime import datetime

class ListSong(db.Model):
    """Lista de canciones perteneciente a un usuario."""
    __tablename__ = 'listSong'

    id        = db.Column(db.Integer, primary_key=True, autoincrement=True)
    userId    = db.Column(db.Integer, db.ForeignKey('users.id', ondelete='CASCADE'), nullable=False)
    name      = db.Column(db.String(255), nullable=False)
    isDefault = db.Column(db.Boolean, default=False)
    createdAt = db.Column(db.DateTime, default=datetime.utcnow)

    # Relación con el detalle N:M
    songs = db.relationship('ListSongDetail', backref='list', cascade='all, delete-orphan', lazy=True)

    def toDict(self):
        return {
            'id':        self.id,
            'userId':    self.userId,
            'name':      self.name,
            'isDefault': self.isDefault,
            'createdAt': self.createdAt.isoformat() if self.createdAt else None
        }

    @staticmethod
    def createDefaultLists(userId):
        list1 = ListSong(userId=userId, name="Todas las canciones", isDefault=True)
        list2 = ListSong(userId=userId, name="Favoritas", isDefault=True)
        db.session.add(list1)
        db.session.add(list2)
        db.session.commit()


class ListSongDetail(db.Model):
    """Tabla intermedia N:M entre ListSong y Song."""
    __tablename__ = 'listSongDetail'

    listSongId = db.Column(db.Integer, db.ForeignKey('listSong.id', ondelete='CASCADE'), primary_key=True)
    songId     = db.Column(db.Integer, db.ForeignKey('song.id', ondelete='CASCADE'), primary_key=True)
