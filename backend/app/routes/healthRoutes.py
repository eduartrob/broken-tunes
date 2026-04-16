# backend/app/routes/healthRoutes.py
# Ruta de salud para healthcheck de Docker y monitoreo
from flask import Blueprint, jsonify
from app import db
from sqlalchemy import text

healthBp = Blueprint('health', __name__, url_prefix='/api')


@healthBp.route('/health', methods=['GET'])
def health():
    """
    Endpoint de health check para Docker y CI/CD.
    Verifica que Flask y la conexión a la BD estén activos.
    """
    try:
        db.session.execute(text('SELECT 1'))
        return jsonify({
            'status': 'ok',
            'service': 'broken-tunes-backend',
            'database': 'connected'
        }), 200
    except Exception as e:
        return jsonify({
            'status': 'error',
            'service': 'broken-tunes-backend',
            'database': 'disconnected',
            'detail': str(e)
        }), 503

@healthBp.route('/ping', methods=['GET'])
def ping():
    """
    Endpoint ultra-ligero para medir latencia de red (RTT).
    """
    import time
    return jsonify({
        'status': 'pong',
        'timestamp': time.time()
    }), 200
