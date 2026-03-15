# backend/tests/api/test_api_handlers.py
import pytest
from unittest.mock import patch, MagicMock
from flask_jwt_extended import create_access_token
import json

# Fixture para obtener un token válido para los casos de éxito mockeados
@pytest.fixture
def valid_token(app):
    with app.app_context():
        return create_access_token(identity="1")

# --- 1. Pruebas de malformación y faltantes ---

def test_register_malformed_json(client):
    """1. POST /api/auth/register con JSON malformado (String en lugar de objeto)."""
    response = client.post('/api/auth/register', data="no es un json", content_type='application/json')
    assert response.status_code == 400
    # Si Flask retorna un error HTML estándar, response.json será None.
    # Pero el status code 400 es lo que importa para la robustez.
    if response.json:
        assert "error" in response.json

def test_login_malformed_json(client):
    """2. POST /api/auth/login con cuerpo vacío o malformado."""
    # Enviamos datos vacíos pero con content_type json
    response = client.post('/api/auth/login', data="{}", content_type='application/json')
    assert response.status_code == 400
    if response.json:
        assert "error" in response.json

def test_add_song_missing_id(client, valid_token):
    """3. POST /api/lists/1/songs sin songId en el body."""
    headers = {"Authorization": f"Bearer {valid_token}"}
    response = client.post('/api/lists/1/songs', headers=headers, json={})
    assert response.status_code == 400
    assert "ID de canción requerido" in response.json['error']

def test_create_list_malformed_json(client, valid_token):
    """4. POST /api/lists/ con JSON inválido."""
    headers = {"Authorization": f"Bearer {valid_token}"}
    # Enviamos un JSON con error de sintaxis
    response = client.post('/api/lists/', headers=headers, data='{"name": "Incompleto"', content_type='application/json')
    assert response.status_code == 400

# --- 2. Pruebas de Seguridad (JWT) ---

def test_me_missing_token(client):
    """5. GET /api/auth/me sin cabecera de autorización."""
    response = client.get('/api/auth/me')
    assert response.status_code == 401
    assert "Missing Authorization Header" in str(response.json)

def test_get_lists_no_token(client):
    """6. GET /api/lists/ sin token."""
    response = client.get('/api/lists/')
    assert response.status_code == 401

def test_create_list_no_token(client):
    """7. POST /api/lists/ sin token."""
    response = client.post('/api/lists/', json={"name": "Test"})
    assert response.status_code == 401

def test_me_invalid_token(client):
    """8. GET /api/auth/me con token mal estructurado."""
    headers = {"Authorization": "Bearer token_falso_y_muy_corto"}
    response = client.get('/api/auth/me', headers=headers)
    assert response.status_code == 422 # JWT malformado suele dar 422 en flask-jwt-extended

# --- 3. Pruebas Funcionales Mockeadas (Sin DB) ---

@patch('app.routes.authRoutes.get_auth_controller')
def test_auth_me_success_mock(mock_get_ctrl, client, valid_token):
    """9. GET /api/auth/me con éxito mockeando el controlador."""
    mock_ctrl = MagicMock()
    mock_ctrl.getProfile.return_value = ({"user": {"id": 1, "name": "Mocked User"}}, 200)
    mock_get_ctrl.return_value = mock_ctrl
    
    headers = {"Authorization": f"Bearer {valid_token}"}
    response = client.get('/api/auth/me', headers=headers)
    
    assert response.status_code == 200
    assert response.json['user']['name'] == "Mocked User"
    mock_ctrl.getProfile.assert_called_once_with("1")

@patch('app.routes.listSongRoutes.ListSongController')
def test_get_lists_success_mock(mock_list_ctrl, client, valid_token):
    """10. GET /api/lists/ con éxito mockeando el controlador."""
    mock_list_ctrl.getUserLists.return_value = ([{"id": 1, "name": "Lista Mock"}], 200)
    
    headers = {"Authorization": f"Bearer {valid_token}"}
    response = client.get('/api/lists/', headers=headers)
    
    assert response.status_code == 200
    assert response.json[0]['name'] == "Lista Mock"
    mock_list_ctrl.getUserLists.assert_called_once_with("1")
