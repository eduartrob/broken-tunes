# backend/app/models/userModel.py
# Modelo: users — SQLAlchemy (camelCase)

from backend.app import db
from datetime import datetime


class User(db.Model):
    __tablename__ = 'users'

    id           = db.Column(db.Integer, primary_key=True, autoincrement=True)
    name         = db.Column(db.String(100), nullable=False)
    email        = db.Column(db.String(255), nullable=False, unique=True)
    passwordHash = db.Column(db.String(255), nullable=False)
    resetToken   = db.Column(db.String(255), nullable=True)
    tokenExpiry  = db.Column(db.DateTime, nullable=True)
    createdAt    = db.Column(db.DateTime, default=datetime.utcnow)

    # Relación: un usuario tiene muchas listas
    lists = db.relationship('ListSong', backref='user', cascade='all, delete-orphan', lazy=True)

    def toDict(self):
        return {
            'id':        self.id,
            'name':      self.name,
            'email':     self.email,
            'createdAt': self.createdAt.isoformat() if self.createdAt else None
        }
