import pytest
import io
import json
from unittest.mock import patch, MagicMock
from app import db
from app.models.userModel import User
from app.models.songModel import Song
from app.models.listSongModel import ListSong

class TestE2EFlows:

    # --- 1. GESTIÓN DE IDENTIDAD (5 tests) ---

    def test_register_success(self, client):
        """PU-72/E2E: Registro exitoso y creación de listas default."""
        response = client.post('/api/auth/register', json={
            'name': 'Test User',
            'email': 'test@example.com',
            'password': 'password123'
        })
        assert response.status_code == 201
        assert "Usuario registrado" in response.get_json()['message']
        
        # Verificar en BD
        user = User.query.filter_by(email='test@example.com').first()
        assert user is not None
        # Verificar listas default
        lists = ListSong.query.filter_by(userId=user.id).all()
        assert len(lists) >= 2 # Favoritas y Todas
    def test_register_duplicate_email(self, client):
        """PU-76: Bloqueo de registro con email duplicado."""
        client.post('/api/auth/register', json={
            'name': 'User 1', 'email': 'dup@example.com', 'password': '123'
        })
        response = client.post('/api/auth/register', json={
            'name': 'User 2', 'email': 'dup@example.com', 'password': '456'
        })
        assert response.status_code == 400
        assert "El correo ya está registrado" in response.get_json()['error']

    def test_login_success(self, client):
        """E2E: Login con credenciales correctas (JWT)."""
        client.post('/api/auth/register', json={
            'name': 'Login User', 'email': 'login@example.com', 'password': 'password123'
        })
        response = client.post('/api/auth/login', json={
            'email': 'login@example.com',
            'password': 'password123'
        })
        assert response.status_code == 200
        assert 'token' in response.get_json()

    def test_login_fail(self, client):
        """E2E: Login fallido con contraseña incorrecta."""
        client.post('/api/auth/register', json={
            'name': 'Fail User', 'email': 'fail@example.com', 'password': 'password123'
        })
        response = client.post('/api/auth/login', json={
            'email': 'fail@example.com',
            'password': 'wrongpassword'
        })
        assert response.status_code == 401

    def test_get_profile_me(self, client):
        """E2E: Obtención de perfil /me con acceso JWT."""
        client.post('/api/auth/register', json={
            'name': 'Profile User', 'email': 'me@example.com', 'password': '123'
        })
        login_res = client.post('/api/auth/login', json={'email': 'me@example.com', 'password': '123'})
        token = login_res.get_json()['token']
        
        response = client.get('/api/auth/me', headers={'Authorization': f'Bearer {token}'})
        assert response.status_code == 200
        assert response.get_json()['user']['email'] == 'me@example.com'

    # --- 2. CICLO DE VIDA DE CANCIONES (5 tests) ---

    @patch('app.services.ftpService.FTP')
    def test_upload_song_success(self, mock_ftp, client):
        """PU-81/101: Subida exitosa de MP3."""
        data = {
            'title': 'E2E Song',
            'artist': 'E2E Artist',
            'file': (io.BytesIO(b"fake mp3 data"), 'test.mp3')
        }
        response = client.post('/api/songs/', data=data, content_type='multipart/form-data')
        assert response.status_code == 201
        assert response.get_json()['title'] == 'E2E Song'
        
        song = Song.query.filter_by(title='E2E Song').first()
        assert song.ftpPath.startswith('/songs/')
        assert song.ftpPath.endswith('.mp3')

    def test_get_all_songs(self, client):
        """PU-06/57: Listado público de canciones."""
        response = client.get('/api/songs/')
        assert response.status_code == 200
        assert isinstance(response.get_json(), list)

    def test_upload_invalid_format(self, client):
        """PU-84: Intento de subida con extensión no permitida."""
        data = {
            'title': 'Virus', 'file': (io.BytesIO(b"data"), 'test.exe')
        }
        response = client.post('/api/songs/', data=data, content_type='multipart/form-data')
        # Depende de la implementación del controlador, pero debería dar error
        assert response.status_code in [400, 500] 

    @patch('app.services.ftpService.FTP')
    def test_delete_song(self, mock_ftp, client):
        """PU-86/110: Eliminación completa de canción."""
        song = Song(title="To Delete", artist="Artist", ftpPath="delete.mp3")
        db.session.add(song)
        db.session.commit()
        
        response = client.delete(f'/api/songs/{song.id}')
        assert response.status_code == 200
        assert Song.query.get(song.id) is None

    @patch('app.services.ftpService.FTP')
    def test_stream_song(self, mock_ftp, client):
        """PU-102: Streaming de audio verificando headers."""
        mock_ftp.return_value.retrbinary.side_effect = lambda cmd, callback: callback(b"audio data")
        
        song = Song(title="Stream", artist="Artist", ftpPath="stream.mp3")
        db.session.add(song)
        db.session.commit()
        
        response = client.get(f'/api/songs/{song.id}/play')
        assert response.status_code == 200
        assert response.mimetype == 'audio/mpeg'

    # --- 3. ORQUESTACIÓN DE LISTAS (5 tests) ---

    def test_create_custom_list(self, client):
        """E2E: Crear nueva lista personalizada."""
        client.post('/api/auth/register', json={'name': 'L', 'email': 'l@ex.com', 'password': '1'})
        token = client.post('/api/auth/login', json={'email': 'l@ex.com', 'password': '1'}).get_json()['token']
        
        response = client.post('/api/lists/', json={'name': 'My Rock'}, headers={'Authorization': f'Bearer {token}'})
        assert response.status_code == 201
        assert response.get_json()['name'] == 'My Rock'

    def test_delete_protected_list_fail(self, client):
        """E2E: Impedir borrado de lista por defecto."""
        client.post('/api/auth/register', json={'name': 'X', 'email': 'x@ex.com', 'password': '1'})
        token = client.post('/api/auth/login', json={'email': 'x@ex.com', 'password': '1'}).get_json()['token']
        
        user = User.query.filter_by(email='x@ex.com').first()
        todas_list = ListSong.query.filter_by(userId=user.id, name='Todas las canciones').first()
        
        response = client.delete(f'/api/lists/{todas_list.id}', headers={'Authorization': f'Bearer {token}'})
        assert response.status_code == 403

    def test_get_list_details(self, client):
        """E2E: Consultar detalles de una lista."""
        client.post('/api/auth/register', json={'name': 'Det', 'email': 'det@ex.com', 'password': '1'})
        token = client.post('/api/auth/login', json={'email': 'det@ex.com', 'password': '1'}).get_json()['token']
        user = User.query.filter_by(email='det@ex.com').first()
        list_obj = ListSong.query.filter_by(userId=user.id).first()
        
        response = client.get(f'/api/lists/{list_obj.id}', headers={'Authorization': f'Bearer {token}'})
        assert response.status_code == 200
        assert 'songs' in response.get_json()

    def test_list_user_lists(self, client):
        """E2E: Obtener todas las listas del usuario."""
        client.post('/api/auth/register', json={'name': 'Usr', 'email': 'usr@ex.com', 'password': '1'})
        token = client.post('/api/auth/login', json={'email': 'usr@ex.com', 'password': '1'}).get_json()['token']
        
        response = client.get('/api/lists/', headers={'Authorization': f'Bearer {token}'})
        assert response.status_code == 200
        assert len(response.get_json()) >= 2

    def test_delete_custom_list_success(self, client):
        """E2E: Eliminar lista personalizada."""
        client.post('/api/auth/register', json={'name': 'Del', 'email': 'del@ex.com', 'password': '1'})
        token = client.post('/api/auth/login', json={'email': 'del@ex.com', 'password': '1'}).get_json()['token']
        
        res_create = client.post('/api/lists/', json={'name': 'To Del'}, headers={'Authorization': f'Bearer {token}'})
        list_id = res_create.get_json()['id']
        
        response = client.delete(f'/api/lists/{list_id}', headers={'Authorization': f'Bearer {token}'})
        assert response.status_code == 200
        assert ListSong.query.get(list_id) is None

    # --- 4. FLUJOS COMBINADOS PURE E2E (5 tests) ---

    @patch('app.services.ftpService.FTP')
    def test_full_user_flow(self, mock_ftp, client):
        """PU-101+110: Flujo Full: Registro -> Upload -> Add List -> Delete."""
        # 1. Registro
        client.post('/api/auth/register', json={'name': 'Full', 'email': 'full@ex.com', 'password': '123'})
        token = client.post('/api/auth/login', json={'email': 'full@ex.com', 'password': '123'}).get_json()['token']
        
        # 2. Upload
        res_up = client.post('/api/songs/', data={'title': 'S', 'file': (io.BytesIO(b"d"), 's.mp3')}, content_type='multipart/form-data')
        song_id = res_up.get_json()['id']
        
        # 3. Add a lista "Todas"
        user = User.query.filter_by(email='full@ex.com').first()
        fav_list = ListSong.query.filter_by(userId=user.id, name='Favoritas').first()
        client.post(f'/api/lists/{fav_list.id}/songs', json={'songId': song_id}, headers={'Authorization': f'Bearer {token}'})
        
        # 4. Verificar presencia
        res_det = client.get(f'/api/lists/{fav_list.id}', headers={'Authorization': f'Bearer {token}'})
        assert any(s['id'] == song_id for s in res_det.get_json()['songs'])
        
        # 5. Borrar canción y verificar cascada
        client.delete(f'/api/songs/{song_id}')
        res_det_post = client.get(f'/api/lists/{fav_list.id}', headers={'Authorization': f'Bearer {token}'})
        assert not any(s['id'] == song_id for s in res_det_post.get_json()['songs'])

    def test_guest_flow_denial(self, client):
        """E2E/Seguridad: Invitado bloqueado."""
        response = client.post('/api/lists/', json={'name': 'Try'})
        assert response.status_code == 401

    def test_multi_list_persistence(self, client):
        """E2E: Una canción en varias listas."""
        client.post('/api/auth/register', json={'name': 'M', 'email': 'm@ex.com', 'password': '1'})
        token = client.post('/api/auth/login', json={'email': 'm@ex.com', 'password': '1'}).get_json()['token']
        user = User.query.filter_by(email='m@ex.com').first()
        
        song = Song(title="Multi", artist="A", ftpPath="m.mp3")
        db.session.add(song)
        db.session.commit()
        
        l1 = ListSong.query.filter_by(userId=user.id, name='Favoritas').first()
        l2 = client.post('/api/lists/', json={'name': 'L2'}, headers={'Authorization': f'Bearer {token}'}).get_json()
        
        client.post(f'/api/lists/{l1.id}/songs', json={'songId': song.id}, headers={'Authorization': f'Bearer {token}'})
        client.post(f'/api/lists/{l2["id"]}/songs', json={'songId': song.id}, headers={'Authorization': f'Bearer {token}'})
        
        res_l1 = client.get(f'/api/lists/{l1.id}', headers={'Authorization': f'Bearer {token}'})
        res_l2 = client.get(f'/api/lists/{l2["id"]}', headers={'Authorization': f'Bearer {token}'})
        
        assert len(res_l1.get_json()['songs']) == 1
        assert len(res_l2.get_json()['songs']) == 1

    def test_cross_user_security(self, client):
        """PU-96: Impedir ver listas de otros."""
        client.post('/api/auth/register', json={'name': 'A', 'email': 'a@ex.com', 'password': '1'})
        client.post('/api/auth/register', json={'name': 'B', 'email': 'b@ex.com', 'password': '1'})
        
        token_a = client.post('/api/auth/login', json={'email': 'a@ex.com', 'password': '1'}).get_json()['token']
        user_b = User.query.filter_by(email='b@ex.com').first()
        list_b = ListSong.query.filter_by(userId=user_b.id).first()
        
        response = client.get(f'/api/lists/{list_b.id}', headers={'Authorization': f'Bearer {token_a}'})
        assert response.status_code == 404

    def test_cascade_delete_user(self, client):
        """PU-77: Borrar usuario borra sus listas."""
        client.post('/api/auth/register', json={'name': 'U', 'email': 'u@ex.com', 'password': '1'})
        user = User.query.filter_by(email='u@ex.com').first()
        list_obj = ListSong.query.filter_by(userId=user.id).first()
        list_id = list_obj.id if list_obj else None
        
        if list_id:
            db.session.delete(user)
            db.session.commit()
            assert ListSong.query.get(list_id) is None

    # --- 5. CASOS DE BORDE Y ERRORES (5 tests) ---

    def test_route_not_found(self, client):
        """PU-04: 404 en ruta inexistente."""
        response = client.get('/api/no_exist')
        assert response.status_code == 404

    def test_bad_jwt_format(self, client):
        """E2E/Seguridad: JWT inválido."""
        response = client.get('/api/lists/', headers={'Authorization': 'Bearer NOT_A_TOKEN'})
        assert response.status_code in [401, 422]

    def test_upload_empty_filename(self, client):
        """PU-40: Error nombre vacío."""
        response = client.post('/api/songs/', data={'file': (io.BytesIO(b""), '')}, content_type='multipart/form-data')
        assert response.status_code == 400

    def test_add_inexistent_song_to_list(self, client):
        """E2E: Error canción que no existe."""
        client.post('/api/auth/register', json={'name': 'U', 'email': 'e@ex.com', 'password': '1'})
        token = client.post('/api/auth/login', json={'email': 'e@ex.com', 'password': '1'}).get_json()['token']
        l_obj = ListSong.query.first()
        l_id = l_obj.id if l_obj else 0
        
        response = client.post(f'/api/lists/{l_id}/songs', json={'songId': 9999}, headers={'Authorization': f'Bearer {token}'})
        assert response.status_code == 404

    def test_remove_song_not_in_list(self, client):
        """E2E: Quitar canción que no está asociada."""
        client.post('/api/auth/register', json={'name': 'U', 'email': 'r@ex.com', 'password': '1'})
        token = client.post('/api/auth/login', json={'email': 'r@ex.com', 'password': '1'}).get_json()['token']
        user = User.query.filter_by(email='r@ex.com').first()
        l_obj = ListSong.query.filter_by(userId=user.id).first()
        l_id = l_obj.id if l_obj else 0
        
        response = client.delete(f'/api/lists/{l_id}/songs/1', headers={'Authorization': f'Bearer {token}'})
        assert response.status_code == 404

    # --- 6. INTEGRACIÓN Y PERSISTENCIA (5 tests) ---

    @patch('app.services.ftpService.FTP')
    def test_ftp_fail_rolls_back_db(self, mock_ftp, client):
        """E2E/Resiliencia: Error FTP revierte BD."""
        mock_ftp.return_value.storbinary.side_effect = Exception("FTP Down")
        
        data = {'title': 'Rollback', 'file': (io.BytesIO(b"d"), 'r.mp3')}
        client.post('/api/songs/', data=data, content_type='multipart/form-data')
        
        # No debe existir en BD
        assert Song.query.filter_by(title='Rollback').first() is None

    def test_json_mimetype_check(self, client):
        """PU-02: Verificación de Content-Type JSON."""
        response = client.get('/api/songs/')
        assert response.mimetype == 'application/json'

    def test_song_id_consistency_navigation(self, client):
        """E2E: Consistencia de IDs entre endpoints."""
        song = Song(title="Consist", artist="A", ftpPath="c.mp3")
        db.session.add(song)
        db.session.commit()
        
        res_list = client.get('/api/songs/').get_json()
        song_from_list = next(s for s in res_list if s['title'] == 'Consist')
        assert song_from_list['id'] == song.id

    def test_wrong_method_all_songs(self, client):
        """PU-05: Método no permitido."""
        response = client.put('/api/songs/')
        assert response.status_code == 405

    def test_unauthorized_me_access(self, client):
        """E2E/Seguridad: /me sin token."""
        response = client.get('/api/auth/me')
        assert response.status_code == 401
