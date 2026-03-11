# backend/run.py
# Punto de entrada de la aplicación Flask
# Uso: python backend/run.py

import os
from backend.app import createApp

env = os.getenv('FLASK_ENV', 'dev')
app = createApp(env)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
