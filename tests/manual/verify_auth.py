import unittest
from unittest.mock import MagicMock
from app.controllers.authController import AuthController

class TestAuthLogic(unittest.TestCase):
    def setUp(self):
        self.mock_user_model = MagicMock()
        self.mock_list_song_model = MagicMock()
        self.mock_bcrypt = MagicMock()
        self.controller = AuthController(
            self.mock_user_model, 
            self.mock_list_song_model, 
            self.mock_bcrypt
        )

    def test_register_success(self):
        # Setup
        self.mock_bcrypt.generate_password_hash.return_value = b'hashed_pw'
        self.mock_user_model.createUser.return_value = 1
        
        # Execute
        response, status = self.controller.register("Test User", "test@example.com", "password")
        
        # Assert
        self.assertEqual(status, 201)
        self.mock_user_model.createUser.assert_called_with("Test User", "test@example.com", 'hashed_pw')
        self.mock_list_song_model.createDefaultLists.assert_called_with(1)

    def test_login_success(self):
        # Setup
        # user = (id, name, email, password_hash)
        self.mock_user_model.getUserByEmail.return_value = (1, "Test User", "test@example.com", "hashed_pw")
        self.mock_bcrypt.check_password_hash.return_value = True
        
        # We need to mock create_access_token because it requires a Flask app context
        with unittest.mock.patch('flask_jwt_extended.create_access_token', return_value='test_token'):
            # Execute
            response, status = self.controller.login("test@example.com", "password")
            
            # Assert
            self.assertEqual(status, 200)
            self.assertEqual(response['token'], 'test_token')

if __name__ == '__main__':
    unittest.main()
