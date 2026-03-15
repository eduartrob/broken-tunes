from app.models.songModel import Song
from app import db
import json

def test_healthcheck_like_base(client):
    """Prueba que el app.py instanciado responda (el comportamiento base)"""
    # Como tal no hay endpoint / o /api/health en songRoutes, pero podemos
    # verificar que un endpoint de error 404 estandar funcione o si hay un endpoint.
    response = client.get('/no_existe')
    assert response.status_code == 404

def test_get_all_songs_empty(client):
    """Debe regresar un array vacío si no hay canciones."""
    response = client.get('/api/songs/')
    assert response.status_code == 200
    assert response.json == []

def test_get_all_songs_with_data(app, client):
    """Debe regresar canciones cuando hay data en la base (Regresión del flujo MP3)"""
    with app.app_context():
        cancion = Song(
            title="Bohemian Rhapsody",
            artist="Queen",
            ftpPath="/songs/queen.mp3"
        )
        db.session.add(cancion)
        db.session.commit()

    response = client.get('/api/songs/')
    assert response.status_code == 200
    data = response.json
    assert len(data) == 1
    assert data[0]['title'] == "Bohemian Rhapsody"
    assert data[0]['artist'] == "Queen"
