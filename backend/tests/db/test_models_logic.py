# backend/tests/db/test_models_logic.py
import pytest
from sqlalchemy.exc import IntegrityError
from app.models.userModel import User
from app.models.listSongModel import ListSong, ListSongDetail
from app.models.songModel import Song
from app import db

# --- 1. Pruebas de Restricciones y Creación ---

def test_user_model_creation(app):
    """1. Verificar que se puede crear un usuario y sus propiedades se guardan bien."""
    with app.app_context():
        user = User.createUser("DB Test", "dbtest@example.com", "pass123")
        assert user.id is not None
        assert user.name == "DB Test"
        assert user.checkPassword("pass123")

def test_user_null_name(app):
    """2. No se debe permitir crear un usuario sin nombre."""
    with app.app_context():
        user = User(email="noname@example.com", passwordHash="xyz")
        db.session.add(user)
        with pytest.raises(IntegrityError):
            db.session.commit()
        db.session.rollback()

def test_user_duplicate_email(app):
    """3. Restricción de unicidad en el correo electrónico."""
    with app.app_context():
        User.createUser("User A", "dup@example.com", "pass")
        user2 = User(name="User B", email="dup@example.com", passwordHash="pass")
        db.session.add(user2)
        with pytest.raises(IntegrityError):
            db.session.commit()
        db.session.rollback()

def test_song_model_creation(app):
    """4. Verificar almacenamiento de propiedades básicas de una canción."""
    with app.app_context():
        song = Song(title="Test Song", artist="Artist X", ftpPath="/path/to/song.mp3", fileSizeKb=3500)
        db.session.add(song)
        db.session.commit()
        assert song.id is not None
        assert song.title == "Test Song"
        assert song.fileSizeKb == 3500

# --- 2. Pruebas de Lógica de Negocio (Modelos) ---

def test_automatic_lists_on_creation(app):
    """5. Verificar que el método estático createDefaultLists genera las listas correctas."""
    with app.app_context():
        user = User.createUser("List Owner", "lists@example.com", "pass")
        ListSong.createDefaultLists(user.id)
        
        user_lists = ListSong.query.filter_by(userId=user.id).all()
        assert len(user_lists) == 2
        names = [l.name for l in user_lists]
        assert "Todas las canciones" in names
        assert "Favoritas" in names
        assert all(l.isDefault for l in user_lists)

def test_list_owner_association(app):
    """6. Verificar que las listas pertenecen al usuario correcto."""
    with app.app_context():
        u1 = User.createUser("U1", "u1@example.com", "p")
        u2 = User.createUser("U2", "u2@example.com", "p")
        l1 = ListSong(userId=u1.id, name="U1 List")
        db.session.add(l1)
        db.session.commit()
        
        assert l1.user.id == u1.id
        assert len(u1.lists) == 1
        assert len(u2.lists) == 0

# --- 3. Pruebas de Integridad Referencial (Cascadas) ---

def test_cascade_delete_user_lists(app):
    """7. Borrar un usuario debe borrar sus listas (OnDelete CASCADE)."""
    with app.app_context():
        user = User.createUser("Delete Me", "bye@example.com", "pass")
        ListSong.createDefaultLists(user.id)
        
        db.session.delete(user)
        db.session.commit()
        
        remaining_lists = ListSong.query.filter_by(userId=user.id).all()
        assert len(remaining_lists) == 0

def test_cascade_delete_list_details(app, client):
    """8. Borrar una lista debe borrar sus entradas en la tabla intermedia N:M."""
    with app.app_context():
        user = User.createUser("Detail Owner", "detail@example.com", "p")
        song = Song(title="S1", artist="A1", ftpPath="f1")
        db.session.add(song)
        db.session.commit()
        
        plist = ListSong(userId=user.id, name="My List")
        db.session.add(plist)
        db.session.commit()
        
        detail = ListSongDetail(listSongId=plist.id, songId=song.id)
        db.session.add(detail)
        db.session.commit()
        
        # Verificar que existe el detalle
        assert ListSongDetail.query.filter_by(listSongId=plist.id).count() == 1
        
        # Borrar la lista
        db.session.delete(plist)
        db.session.commit()
        
        # El detalle debe haber desaparecido
        assert ListSongDetail.query.filter_by(listSongId=plist.id).count() == 0
        # La canción debe seguir existiendo
        assert Song.query.get(song.id) is not None

def test_list_name_null_constraint(app):
    """9. Una lista no puede existir sin nombre."""
    with app.app_context():
        user = User.createUser("Owner", "owner@example.com", "p")
        plist = ListSong(userId=user.id, name=None)
        db.session.add(plist)
        with pytest.raises(IntegrityError):
            db.session.commit()
        db.session.rollback()

def test_list_song_default_flag(app):
    """10. Verificar el comportamiento del campo isDefault."""
    with app.app_context():
        user = User.createUser("U", "default@example.com", "p")
        l_def = ListSong(userId=user.id, name="Default", isDefault=True)
        l_custom = ListSong(userId=user.id, name="Custom", isDefault=False)
        db.session.add_all([l_def, l_custom])
        db.session.commit()
        
        assert l_def.isDefault is True
        assert l_custom.isDefault is False
