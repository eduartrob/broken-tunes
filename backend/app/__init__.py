# backend/app/__init__.py
# Inicialización de la aplicación Flask

import os
import psycopg2
from flask import Flask
from flask_bcrypt import Bcrypt
from flask_jwt_extended import JWTManager
from config import config

bcrypt = Bcrypt()
jwt = JWTManager()

def create_app(config_name='default'):
    app = Flask(__name__)
    app.config.from_object(config[config_name])

    # Inicializar extensiones
    bcrypt.init_app(app)
    jwt.init_app(app)

    # Configurar base de datos (Psycopg2)
    # En una aplicación real se usaría un pool de conexiones
    db_conn = psycopg2.connect(
        host=app.config['POSTGRES_HOST'],
        user=app.config['POSTGRES_USER'],
        password=app.config['POSTGRES_PASSWORD'],
        database=app.config['POSTGRES_DB']
    )
    app.db = db_conn

    # Registrar Blueprints
    from .routes.authRoutes import authBp
    app.register_blueprint(authBp)
    
    # Podríamos registrar otros blueprints aquí:
    # from .routes.songRoutes import songBp
    # app.register_blueprint(songBp)

    return app
