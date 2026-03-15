# backend/app/controllers/authController.py
# Controller: Auth — lógica de negocio para autenticación (camelCase)

class AuthController:
    """
    Lógica de negocio para autenticación de usuarios.
    Convención: camelCase.
    """

    def __init__(self, userModel):
        self.userModel = userModel

    def register(self, name, email, password):
        pass  # TODO: hashear password, crear usuario, crear listas default

    def login(self, email, password):
        pass  # TODO: verificar credenciales, generar token

    def logout(self, token):
        pass  # TODO: invalidar token

    def recoverPassword(self, email):
        pass  # TODO: generar resetToken, enviar correo

    def resetPassword(self, token, newPassword):
        pass  # TODO: verificar token, actualizar password
