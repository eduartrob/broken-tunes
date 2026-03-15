import pytest
import os
from unittest.mock import MagicMock, patch
from io import BytesIO
from app.services.ftpService import FtpService

class TestFtpService:

    @pytest.fixture
    def ftp_service(self):
        return FtpService(host='localhost', user='user', password='password', baseDir='/songs')

    @patch('app.services.ftpService.FTP')
    def test_init(self, mock_ftp):
        """1. Verificación de la inicialización de atributos."""
        service = FtpService(host='remotehost', user='admin', password='123', baseDir='/music')
        assert service.host == 'remotehost'
        assert service.user == 'admin'
        assert service.password == '123'
        assert service.baseDir == '/music'

    @patch('app.services.ftpService.FTP')
    def test_connect_success(self, mock_ftp_class, ftp_service):
        """2. Verificación de llamadas a connect, login y set_pasv."""
        mock_ftp = mock_ftp_class.return_value
        
        with patch.object(FtpService, '_ensureDir') as mock_ensure:
            ftp_service._connect()
            
            mock_ftp.connect.assert_called_once_with('localhost', 21, timeout=10)
            mock_ftp.login.assert_called_once_with('user', 'password')
            mock_ftp.set_pasv.assert_called_once_with(True)
            mock_ensure.assert_called_once_with(mock_ftp, '/songs')
            mock_ftp.cwd.assert_called_once_with('/songs')

    def test_ensure_dir_already_exists(self, ftp_service):
        """3. Simular que el directorio ya existe (cwd funciona)."""
        mock_ftp = MagicMock()
        ftp_service._ensureDir(mock_ftp, '/songs/rock')
        
        # Debe intentar entrar a 'songs' y luego a 'rock'
        assert mock_ftp.cwd.call_count == 2
        mock_ftp.mkd.assert_not_called()

    def test_ensure_dir_creates_new(self, ftp_service):
        """4. Simular creación de directorio si no existe (mkd se llama tras error en cwd)."""
        mock_ftp = MagicMock()
        # Fallar el primer CWD para forzar MKD
        mock_ftp.cwd.side_effect = [Exception("No such dir"), None] 
        
        ftp_service._ensureDir(mock_ftp, '/newdir')
        
        mock_ftp.mkd.assert_called_once_with('newdir')
        assert mock_ftp.cwd.call_count == 2 # 1 fallido, 1 después de mkd

    @patch('app.services.ftpService.FTP')
    def test_upload_bytes(self, mock_ftp_class, ftp_service):
        """5. Probar subida pasando un objeto de tipo bytes."""
        mock_ftp = mock_ftp_class.return_value
        with patch.object(FtpService, '_connect', return_value=mock_ftp):
            result = ftp_service.upload(b"test data", "test.mp3")
            
            assert result == "/songs/test.mp3"
            mock_ftp.storbinary.assert_called_once()
            args, _ = mock_ftp.storbinary.call_args
            assert args[0] == 'STOR test.mp3'
            mock_ftp.quit.assert_called_once()

    @patch('app.services.ftpService.FTP')
    def test_upload_file_like(self, mock_ftp_class, ftp_service):
        """6. Probar subida pasando un objeto de tipo BytesIO."""
        mock_ftp = mock_ftp_class.return_value
        with patch.object(FtpService, '_connect', return_value=mock_ftp):
            file_data = BytesIO(b"file like data")
            result = ftp_service.upload(file_data, "file.mp3")
            
            assert result == "/songs/file.mp3"
            mock_ftp.storbinary.assert_called_once()
            mock_ftp.quit.assert_called_once()

    @patch('app.services.ftpService.FTP')
    def test_upload_error_handling(self, mock_ftp_class, ftp_service):
        """7. Asegurar que ftp.quit() se llame incluso si ocurre un error."""
        mock_ftp = mock_ftp_class.return_value
        mock_ftp.storbinary.side_effect = Exception("FTP Error")
        
        with patch.object(FtpService, '_connect', return_value=mock_ftp):
            with pytest.raises(Exception, match="FTP Error"):
                ftp_service.upload(b"some data", "error.mp3")
            
            mock_ftp.quit.assert_called_once()

    @patch('app.services.ftpService.FTP')
    def test_delete_success(self, mock_ftp_class, ftp_service):
        """8. Verificar que se llame a ftp.delete con el nombre base."""
        mock_ftp = mock_ftp_class.return_value
        with patch.object(FtpService, '_connect', return_value=mock_ftp):
            ftp_service.delete("/songs/delete_me.mp3")
            
            mock_ftp.delete.assert_called_once_with("delete_me.mp3")
            mock_ftp.quit.assert_called_once()

    @patch('app.services.ftpService.FTP')
    def test_delete_ignores_exception(self, mock_ftp_class, ftp_service):
        """9. Verificar que el servicio sea resiliente si el archivo no existe."""
        mock_ftp = mock_ftp_class.return_value
        mock_ftp.delete.side_effect = Exception("Not found")
        
        with patch.object(FtpService, '_connect', return_value=mock_ftp):
            # No debe propagar la excepción
            ftp_service.delete("/songs/missing.mp3")
            
            mock_ftp.delete.assert_called_once()
            mock_ftp.quit.assert_called_once()

    @patch('app.services.ftpService.FTP')
    def test_get_file_success(self, mock_ftp_class, ftp_service):
        """10. Verificar la descarga de archivos y retorno de contenido en bytes."""
        mock_ftp = mock_ftp_class.return_value
        
        def mock_retr(cmd, callback):
            callback(b"downloaded content")
            
        mock_ftp.retrbinary.side_effect = mock_retr
        
        with patch.object(FtpService, '_connect', return_value=mock_ftp):
            content = ftp_service.getFile("/songs/download.mp3")
            
            assert content == b"downloaded content"
            mock_ftp.retrbinary.assert_called_once()
            assert "RETR download.mp3" in mock_ftp.retrbinary.call_args[0][0]
            mock_ftp.quit.assert_called_once()
