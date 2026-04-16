# backend/tests/regression/test_regression_suite.py
# Suite de 10 pruebas de regresión integradas (Pytest)

import pytest
from app.models.userModel import User
from app.models.listSongModel import ListSong, ListSongDetail
from app.models.songModel import Song
from app import db

@pytest.fixture
def auth_token(client):
    """Fixture para registrar un usuario y obtener un token de acceso."""
    register_data = {
        "name": "QA User",
        "email": "qa@example.com",
        "password": "qa_password123"
    }
    client.post('/api/auth/register', json=register_data)
    
    login_data = {
        "email": "qa@example.com",
        "password": "qa_password123"
    }
    response = client.post('/api/auth/login', json=login_data)
    return response.json['token']

# --- 1. Auth & User Flow ---

def test_user_registration(client):
    """1. Verificar registro de usuario exitoso."""
    data = {
        "name": "Nuevo Usuario",
        "email": "nuevo@example.com",
        "password": "password123"
    }
    response = client.post('/api/auth/register', json=data)
    assert response.status_code == 201
    assert "Usuario registrado exitosamente" in response.json['message']

def test_user_registration_duplicate_email(client):
    """2. Evitar registros con el mismo correo."""
    data = {
        "name": "User 1",
        "email": "dup@example.com",
        "password": "password123"
    }
    client.post('/api/auth/register', json=data)
    response = client.post('/api/auth/register', json=data)
    assert response.status_code == 400
    assert "El correo ya está registrado" in response.json['error']

def test_user_login_success(client):
    """3. Login exitoso con credenciales correctas."""
    reg = {
        "name": "Login User",
        "email": "login@example.com",
        "password": "secret_password"
    }
    client.post('/api/auth/register', json=reg)
    
    login = {"email": "login@example.com", "password": "secret_password"}
    response = client.post('/api/auth/login', json=login)
    assert response.status_code == 200
    assert "token" in response.json

def test_user_login_fail(client):
    """4. Login fallido con credenciales incorrectas."""
    login = {"email": "noexiste@example.com", "password": "wrong_password"}
    response = client.post('/api/auth/login', json=login)
    assert response.status_code == 401
    assert "Credenciales inválidas" in response.json['error']

def test_get_user_profile(client, auth_token):
    """5. Obtener perfil del usuario usando JWT."""
    headers = {"Authorization": f"Bearer {auth_token}"}
    response = client.get('/api/auth/me', headers=headers)
    assert response.status_code == 200
    assert response.json['user']['email'] == "qa@example.com"

def test_automatic_default_lists(client):
    """6. Verificación de creación automática de listas (Todas y Favoritas)."""
    reg = {
        "name": "List User",
        "email": "lists@example.com",
        "password": "password123"
    }
    client.post('/api/auth/register', json=reg)
    
    user = User.getUserByEmail("lists@example.com")
    lists = ListSong.query.filter_by(userId=user.id).all()
    names = [l.name for l in lists]
    
    assert "Todas las canciones" in names
    assert "Favoritas" in names
    assert len(lists) == 2

# --- 2. Playlist & Song Association Flow ---

def test_create_custom_playlist(client, auth_token):
    """7. Crear una lista de reproducción personalizada."""
    headers = {"Authorization": f"Bearer {auth_token}"}
    data = {"name": "Rock 80s"}
    response = client.post('/api/lists/', headers=headers, json=data)
    assert response.status_code == 201
    assert response.json['name'] == "Rock 80s"

def test_list_user_playlists(client, auth_token):
    """8. Listar las listas del usuario (incluye las default)."""
    headers = {"Authorization": f"Bearer {auth_token}"}
    response = client.get('/api/lists/', headers=headers)
    assert response.status_code == 200
    # QA User tiene: Todas las canciones, Favoritas y (si la creó el test anterior) Rock 80s
    assert len(response.json) >= 2

def test_add_song_to_playlist(app, client, auth_token):
    """9. Asociación Muchos a Muchos: Añadir canción a lista."""
    with app.app_context():
        # Crear canción de prueba
        song = Song(title="Test Song", artist="Artist", ftpPath="/path.mp3")
        db.session.add(song)
        db.session.commit()
        song_id = song.id
        
        # Obtener una lista del usuario
        user = User.getUserByEmail("qa@example.com")
        playlist = ListSong.query.filter_by(userId=user.id).first()
        playlist_id = playlist.id

    headers = {"Authorization": f"Bearer {auth_token}"}
    data = {"songId": song_id}
    response = client.post(f'/api/lists/{playlist_id}/songs', headers=headers, json=data)
    assert response.status_code == 201
    assert "Canción añadida" in response.json['message']

def test_delete_playlist_protection(client, auth_token):
    """10. Protección: no borrar listas default, pero sí las personalizadas."""
    headers = {"Authorization": f"Bearer {auth_token}"}
    
    # Intentar borrar lista default (ID 1 asumiendo secuencialidad en este test unitario)
    # Buscamos una lista que sea isDefault=True
    response_lists = client.get('/api/lists/', headers=headers)
    default_list_id = [l['id'] for l in response_lists.json if l['isDefault']][0]
    
    response = client.delete(f'/api/lists/{default_list_id}', headers=headers)
    assert response.status_code == 403
    assert "No se pueden eliminar las listas por defecto" in response.json['error']
    
    # Crear y borrar una personalizada
    res_create = client.post('/api/lists/', headers=headers, json={"name": "Temp"})
    temp_id = res_create.json['id']
    response = client.delete(f'/api/lists/{temp_id}', headers=headers)
    assert response.status_code == 200
