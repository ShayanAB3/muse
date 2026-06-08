import os
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials

from src.config import Config

class Crendential:
    _port = 0

    def getYouTube(self):
        creds = None

        # Если токен уже есть — используем
        if os.path.exists(Config.TOKEN_YOUTUBE_FILE):
            creds = Credentials.from_authorized_user_file(Config.TOKEN_YOUTUBE_FILE, Config.YOUTUBE_SCOPES)

        # Если токена нет или он устарел
        if not creds or not creds.valid:
            if creds and creds.expired and creds.refresh_token:
                creds.refresh(Request())
            else:
                # Первый запуск — открывается браузер
                flow = InstalledAppFlow.from_client_secrets_file(
                    Config.CLIENT_SECRET_FILE, Config.YOUTUBE_SCOPES
                )
                creds = flow.run_local_server(port=self._port)

            # Сохраняем токен для следующих запусков
            with open(Config.TOKEN_YOUTUBE_FILE, "w") as f:
                f.write(creds.to_json())

        return creds
    
    def getGoogleDrive(self):
        creds = None

        # Если токен уже есть — используем
        if os.path.exists(Config.TOKEN_GOOGLE_DRIVE_FILE):
            creds = Credentials.from_authorized_user_file(Config.TOKEN_GOOGLE_DRIVE_FILE, Config.DRIVE_SCOPES)

        # Если токена нет или он устарел
        if not creds or not creds.valid:
            if creds and creds.expired and creds.refresh_token:
                creds.refresh(Request())
            else:
                # Первый запуск — открывается браузер
                flow = InstalledAppFlow.from_client_secrets_file(
                    Config.CLIENT_SECRET_FILE, Config.DRIVE_SCOPES
                )
                creds = flow.run_local_server(port=self._port)

            # Сохраняем токен для следующих запусков
            with open(Config.TOKEN_GOOGLE_DRIVE_FILE, "w") as f:
                f.write(creds.to_json())

        return creds