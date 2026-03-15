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
        # Hashear password
        pwHash = self.bcrypt.generate_password_hash(password).decode('utf-8')
        
        # Crear usuario
        userId = self.userModel.createUser(name, email, pwHash)
        
        # Crear listas default
        if userId:
            self.listSongModel.createDefaultLists(userId)
            return {"message": "Usuario registrado exitosamente", "userId": userId}, 201
        
        return {"error": "No se pudo crear el usuario"}, 400

    def login(self, email, password):
        user = self.userModel.getUserByEmail(email)
        
        if user and self.bcrypt.check_password_hash(user[3], password): # user[3] is password_hash
            from flask_jwt_extended import create_access_token
            token = create_access_token(identity=str(user[0])) # user[0] is id
            return {
                "message": "Login exitoso",
                "token": token,
                "user": {"id": user[0], "name": user[1], "email": user[2]}
            }, 200
            
        return {"error": "Credenciales inválidas"}, 401

    def logout(self):
        return {"message": "Sesión cerrada"}, 200

    def getProfile(self, userId):
        user = self.userModel.getUserById(userId)
        if user:
            return {
                "user": {"id": user[0], "name": user[1], "email": user[2]}
            }, 200
        return {"error": "Usuario no encontrado"}, 404

    def recoverPassword(self, email):
        pass  # TODO: generar resetToken, enviar correo

    def resetPassword(self, token, newPassword):
        pass  # TODO: verificar token, actualizar password
