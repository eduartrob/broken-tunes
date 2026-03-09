# backend/config.py
# Configuración por entorno: dev, staging, prod

import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = os.getenv('FLASK_SECRET_KEY', 'change-me')

    # PostgreSQL — URI para SQLAlchemy
    DB_USER     = os.getenv('DB_USER', 'brokentunes')
    DB_PASSWORD = os.getenv('DB_PASSWORD', 'brokentunes')
    DB_HOST     = os.getenv('DB_HOST', 'localhost')
    DB_PORT     = os.getenv('DB_PORT', '5432')
    DB_NAME     = os.getenv('DB_NAME', 'broken_tunes')

    SQLALCHEMY_DATABASE_URI = (
        f"postgresql://{os.getenv('DB_USER', 'brokentunes')}"
        f":{os.getenv('DB_PASSWORD', 'brokentunes')}"
        f"@{os.getenv('DB_HOST', 'localhost')}"
        f":{os.getenv('DB_PORT', '5432')}"
        f"/{os.getenv('DB_NAME', 'broken_tunes')}"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # FTP
    FTP_HOST = os.getenv('FTP_HOST', 'localhost')
    FTP_USER = os.getenv('FTP_USER', 'ftpuser')
    FTP_PASS = os.getenv('FTP_PASS', 'ftppass')
    FTP_DIR  = os.getenv('FTP_DIR', '/songs')

    # JWT
    JWT_SECRET_KEY = os.getenv('JWT_SECRET_KEY', 'jwt-change-me')

    DEBUG   = False
    TESTING = False


class DevelopmentConfig(Config):
    DEBUG = True


class StagingConfig(Config):
    DEBUG   = False
    TESTING = True


class ProductionConfig(Config):
    DEBUG   = False
    TESTING = False


config = {
    'dev':     DevelopmentConfig,
    'staging': StagingConfig,
    'prod':    ProductionConfig,
    'default': DevelopmentConfig
}
