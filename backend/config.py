# backend/config.py
# Configuración por entorno: dev, staging, prod

import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = os.getenv('FLASK_SECRET_KEY', 'change-me')
    DB_HOST     = os.getenv('DB_HOST', '127.0.0.1')
    DB_USER     = os.getenv('DB_USER')
    DB_PASSWORD = os.getenv('DB_PASSWORD')
    DB_NAME     = os.getenv('DB_NAME', 'broken_tunes')
    FTP_HOST    = os.getenv('FTP_HOST', 'ftp')
    FTP_USER    = os.getenv('FTP_USER', 'ftpuser')
    FTP_PASS    = os.getenv('FTP_PASS', 'ftppass')
    FTP_DIR     = os.getenv('FTP_DIR', '/songs')
    DEBUG       = False
    TESTING     = False

class DevelopmentConfig(Config):
    DEBUG = True

class StagingConfig(Config):
    DEBUG = False
    TESTING = True

class ProductionConfig(Config):
    DEBUG = False
    TESTING = False

config = {
    'dev':     DevelopmentConfig,
    'staging': StagingConfig,
    'prod':    ProductionConfig,
    'default': DevelopmentConfig
}
