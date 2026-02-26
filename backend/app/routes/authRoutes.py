# backend/app/routes/authRoutes.py
# Rutas: /api/auth (registro, login, logout, recuperar, reset)

from flask import Blueprint
# from app.controllers.authController import AuthController

authBp = Blueprint('auth', __name__, url_prefix='/api/auth')

@authBp.route('/register', methods=['POST'])
def register():
    pass  # TODO: implementar

@authBp.route('/login', methods=['POST'])
def login():
    pass  # TODO: implementar

@authBp.route('/logout', methods=['POST'])
def logout():
    pass  # TODO: implementar

@authBp.route('/recover', methods=['POST'])
def recoverPassword():
    pass  # TODO: implementar

@authBp.route('/reset', methods=['POST'])
def resetPassword():
    pass  # TODO: implementar
