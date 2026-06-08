import os
from pathlib import Path
from src.config import Config


class DirectoryReader:
    """Класс для чтения содержимого файлов из директории Config.PATH_DOWNLOADS"""
    
    def __init__(self):
        self.downloads_path = Config.PATH_DOWNLOADS
    
    def get_files_in_directory(self) -> list:
        """
        Получает список всех файлов в директории загрузок.
        
        Returns:
            Список имен файлов в директории
        """
        if not os.path.exists(self.downloads_path):
            return []
        
        return [f for f in os.listdir(self.downloads_path) 
                if os.path.isfile(os.path.join(self.downloads_path, f))]