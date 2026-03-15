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
        with self.db.cursor() as cur:
            cur.execute(
                "INSERT INTO users (name, email, password_hash) VALUES (%s, %s, %s) RETURNING id",
                (name, email, passwordHash)
            )
            userId = cur.fetchone()[0]
            self.db.commit()
            return userId

    def getUserByEmail(self, email):
        with self.db.cursor() as cur:
            cur.execute("SELECT id, name, email, password_hash FROM users WHERE email = %s", (email,))
            return cur.fetchone()

    def getUserById(self, userId):
        with self.db.cursor() as cur:
            cur.execute("SELECT id, name, email FROM users WHERE id = %s", (userId,))
            return cur.fetchone()

    def setResetToken(self, userId, token, expiry):
        pass  # TODO: implementar

    def resetPassword(self, token, newPasswordHash):
        pass  # TODO: implementar
