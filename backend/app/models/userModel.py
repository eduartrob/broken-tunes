# backend/app/models/userModel.py
# Modelo: users — CRUD de usuarios (camelCase)
# Tablas: users

class UserModel:
    """
    Operaciones de base de datos para la tabla users.
    Convención: camelCase para nombres de métodos y variables.
    """

    def __init__(self, db):
        self.db = db

    def createUser(self, name, email, passwordHash):
        pass  # TODO: implementar

    def getUserByEmail(self, email):
        pass  # TODO: implementar

    def getUserById(self, userId):
        pass  # TODO: implementar

    def setResetToken(self, userId, token, expiry):
        pass  # TODO: implementar

    def resetPassword(self, token, newPasswordHash):
        pass  # TODO: implementar
