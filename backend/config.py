# backend/config.py
# Configuración por entorno: dev, staging, prod

import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = os.getenv('FLASK_SECRET_KEY', 'change-me')
    JWT_SECRET_KEY = os.getenv('JWT_SECRET_KEY', SECRET_KEY)

    POSTGRES_HOST     = os.getenv('POSTGRES_HOST', 'postgres')
    POSTGRES_USER     = os.getenv('POSTGRES_USER')
    POSTGRES_PASSWORD = os.getenv('POSTGRES_PASSWORD')
    POSTGRES_DB       = os.getenv('POSTGRES_DB', 'broken_tunes')

    SQLALCHEMY_DATABASE_URI = (
        f"postgresql://{POSTGRES_USER}:{POSTGRES_PASSWORD}"
        f"@{POSTGRES_HOST}:5432/{POSTGRES_DB}"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    FTP_HOST    = os.getenv('FTP_HOST', 'ftp')
    FTP_USER    = os.getenv('FTP_USER', 'ftpuser')
    FTP_PASS    = os.getenv('FTP_PASS', 'ftppass')
    FTP_DIR     = os.getenv('FTP_DIR', '/songs')

    # CORS: orígenes permitidos (separados por coma)
    _origins = os.getenv('CORS_ORIGINS', 'http://localhost:3000,http://127.0.0.1:3000,http://localhost:5173,http://127.0.0.1:5173')
    CORS_ORIGINS = [x.strip() for x in _origins.split(',') if x.strip()]

    DEBUG       = False
    TESTING     = False


class DevelopmentConfig(Config):
    DEBUG = True


class StagingConfig(Config):
    DEBUG   = False
    TESTING = True


class ProductionConfig(Config):
    DEBUG   = False
    TESTING = False

class TestingConfig(Config):
    TESTING = True
    SQLALCHEMY_DATABASE_URI = 'sqlite:///:memory:'
    WTF_CSRF_ENABLED = False

config = {
    'dev':         DevelopmentConfig,
    'development': DevelopmentConfig,
    'staging':     StagingConfig,
    'prod':        ProductionConfig,
    'test':        TestingConfig,
    'default':     DevelopmentConfig
}
