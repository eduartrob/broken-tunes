# backend/app/controllers/authController.py
# Controller: Auth — lógica de negocio para autenticación (camelCase)

class AuthController:
    """
    Lógica de negocio para autenticación de usuarios.
    Convención: camelCase.
    """

    def __init__(self, userModel, listSongModel, bcrypt):
        self.userModel = userModel
        self.listSongModel = listSongModel
        self.bcrypt = bcrypt

    def register(self, name, email, password):
        try:
            # Crear usuario
            user = self.userModel.createUser(name, email, password)
            
            # Crear listas default
            if user:
                self.listSongModel.createDefaultLists(user.id)
                return {"message": "Usuario registrado exitosamente", "userId": user.id}, 201
        except Exception as e:
            # Manejar error de correo duplicado
            if "UNIQUE constraint failed: users.email" in str(e) or "duplicate key value violates unique constraint" in str(e):
                return {"error": "El correo ya está registrado"}, 400
            return {"error": str(e)}, 400
        
        return {"error": "No se pudo crear el usuario"}, 400

    def login(self, email, password):
        user = self.userModel.getUserByEmail(email)
        
        if user and user.checkPassword(password):
            from flask_jwt_extended import create_access_token
            token = create_access_token(identity=str(user.id))
            return {
                "message": "Login exitoso",
                "token": token,
                "user": {"id": user.id, "name": user.name, "email": user.email}
            }, 200
            
        return {"error": "Credenciales inválidas"}, 401

    def logout(self):
        return {"message": "Sesión cerrada"}, 200

    def getProfile(self, userId):
        user = self.userModel.getUserById(userId)
        if user:
            return {
                "user": {"id": user.id, "name": user.name, "email": user.email}
            }, 200
        return {"error": "Usuario no encontrado"}, 404

    def recoverPassword(self, email):
        pass  # TODO: generar resetToken, enviar correo

    def resetPassword(self, token, newPassword):
        pass  # TODO: verificar token, actualizar password
