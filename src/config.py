import os
import sys

class Config:
    # Определяем базовую директорию приложения
    if getattr(sys, 'frozen', False):
        # Приложение упаковано (.exe)
        BASE_DIR = os.path.dirname(sys.executable)
    else:
        # Запуск из исходников
        BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    
    PATH_LISTS_MUSICS = os.path.join(BASE_DIR, "data", "music library songs.csv")
    PATH_DOWNLOADS = os.path.join(BASE_DIR, "musics")
    TAKEOUT_ZIP_PATH = os.path.join(BASE_DIR, "data", "music.zip")
    ADB_PATH_EXE = os.path.join(BASE_DIR, "platform-tools", "adb.exe")
    
    TOKEN_YOUTUBE_FILE = os.path.join(BASE_DIR, "tokens", "token_youtube.json")
    TOKEN_GOOGLE_DRIVE_FILE = os.path.join(BASE_DIR, "tokens", "token_google_drive.json")
    
    YOUTUBE_SCOPES = ["https://www.googleapis.com/auth/youtube.readonly"]
    DRIVE_SCOPES = ["https://www.googleapis.com/auth/drive.readonly"]
    CLIENT_SECRET_FILE = os.path.join(BASE_DIR, "client_secret.json")
    TAKEOUT_SEARCH_FILE = "music library songs.csv"