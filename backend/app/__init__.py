# backend/app/__init__.py
# Inicialización de la aplicación Flask con SQLAlchemy y Flask-Migrate

from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_jwt_extended import JWTManager
from backend.config import config

db = SQLAlchemy()
migrate = Migrate()
jwt = JWTManager()

# Ruta de migraciones dentro de backend/
MIGRATIONS_DIR = os.path.join(os.path.dirname(__file__), '..', 'migrations')


def createApp(env='default'):
    app = Flask(__name__)
    app.config.from_object(config[env])

    # Inicializar extensiones
    db.init_app(app)
    migrate.init_app(app, db, directory=MIGRATIONS_DIR)
    jwt.init_app(app)

    # Importar modelos para que Alembic los detecte
    from backend.app.models import userModel, songModel, listSongModel  # noqa: F401

    # Registrar Blueprints
    from backend.app.routes.authRoutes import authBp
    from backend.app.routes.songRoutes import songBp
    from backend.app.routes.listSongRoutes import listSongBp

    app.register_blueprint(authBp)
    app.register_blueprint(songBp)
    app.register_blueprint(listSongBp)

    return app
