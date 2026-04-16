# backend/app/__init__.py
# Inicialización de la aplicación Flask con SQLAlchemy, Flask-Migrate, Bcrypt y JWT

import os
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_jwt_extended import JWTManager
from flask_bcrypt import Bcrypt
from flask_cors import CORS
from flask_caching import Cache
from config import config

db = SQLAlchemy()
migrate = Migrate()
jwt = JWTManager()
bcrypt = Bcrypt()
cache = Cache()

# Ruta de migraciones dentro de backend/
MIGRATIONS_DIR = os.path.join(os.path.dirname(__file__), '..', 'migrations')

def createApp(env='default'):
    app = Flask(__name__)
    app.config.from_object(config[env])

    # CORS: permitir peticiones desde el frontend
    CORS(app, origins=app.config['CORS_ORIGINS'], supports_credentials=True,
         allow_headers=['Content-Type', 'Authorization'], methods=['GET', 'POST', 'PUT', 'PATCH', 'DELETE', 'OPTIONS'])

    # Inicializar extensiones
    db.init_app(app)
    migrate.init_app(app, db, directory=MIGRATIONS_DIR)
    jwt.init_app(app)
    bcrypt.init_app(app)
    cache.init_app(app, config={'CACHE_TYPE': 'SimpleCache', 'CACHE_DEFAULT_TIMEOUT': 300})

    # Importar modelos
    from .models import userModel, songModel, listSongModel  # noqa: F401

    # Registrar Blueprints
    from .routes.authRoutes import authBp
    from .routes.songRoutes import songBp
    from .routes.listSongRoutes import listSongBp
    from .routes.healthRoutes import healthBp

    app.register_blueprint(authBp)
    app.register_blueprint(songBp)
    app.register_blueprint(listSongBp)
    app.register_blueprint(healthBp)

    return app
