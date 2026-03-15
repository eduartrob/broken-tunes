# backend/app/routes/authRoutes.py
# Rutas: /api/auth (registro, login, logout, recuperar, reset)

from flask import Blueprint, request, jsonify, current_app
from flask_jwt_extended import jwt_required, get_jwt_identity
from flask_bcrypt import Bcrypt
from app.controllers.authController import AuthController
from app.models.userModel import UserModel
from app.models.listSongModel import ListSongModel

authBp = Blueprint('auth', __name__, url_prefix='/api/auth')

def get_auth_controller():
    # Instanciamos los modelos y el controlador usando la DB del app actual
    # Nota: bcrypt se importa desde el app o se usa el global si se prefiere
    from app import bcrypt
    db = current_app.db
    userModel = UserModel(db)
    listSongModel = ListSongModel(db)
    return AuthController(userModel, listSongModel, bcrypt)

@authBp.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    if not data:
        return jsonify({"error": "No se proporcionaron datos"}), 400
        
    name = data.get('name')
    email = data.get('email')
    password = data.get('password')
    
    if not all([name, email, password]):
        return jsonify({"error": "Faltan campos (name, email, password)"}), 400
        
    controller = get_auth_controller()
    response, status = controller.register(name, email, password)
    return jsonify(response), status

@authBp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    if not data:
        return jsonify({"error": "No se proporcionaron datos"}), 400
        
    email = data.get('email')
    password = data.get('password')
    
    if not all([email, password]):
        return jsonify({"error": "Faltan campos (email, password)"}), 400
        
    controller = get_auth_controller()
    response, status = controller.login(email, password)
    return jsonify(response), status

@authBp.route('/logout', methods=['POST'])
@jwt_required()
def logout():
    # En una implementación simple, el cliente borra el token.
    # Aquí podríamos añadir el token a una blacklist si estuviera configurada.
    return jsonify({"message": "Sesión cerrada exitosamente"}), 200

@authBp.route('/me', methods=['GET'])
@jwt_required()
def getProfile():
    userId = get_jwt_identity()
    controller = get_auth_controller()
    response, status = controller.getProfile(userId)
    return jsonify(response), status
