import io
import re

from googleapiclient.discovery import build
from googleapiclient.http import MediaIoBaseDownload


class GoogleDrive:
    def __init__(self, creds) -> None:
        self.drive = build("drive", "v3", credentials=creds)

    def _find_folder_id(self, folder_name="Takeout"):
        """Найти ID папки по имени."""
        result = self.drive.files().list(
            q=f"name = '{folder_name}' and mimeType = 'application/vnd.google-apps.folder' and trashed = false",
            fields="files(id, name)"
        ).execute()

        folders = result.get("files", [])
        if not folders:
            print(f"Папка '{folder_name}' не найдена на Google Drive")
            return None

        folder_id = folders[0]["id"]
        print(f"Папка '{folder_name}' найдена: id={folder_id}")
        return folder_id

    def findLatestTakeout(self,
        orderBy="createdTime desc",
        pageSize=10,
        fields="files(id, name, createdTime, size)"
    ):
        """Найти последний Takeout архив на Google Drive."""

        folder_id = self._find_folder_id("Takeout")
        if not folder_id:
            return None

        results = self.drive.files().list(
            q=f"'{folder_id}' in parents and mimeType = 'application/x-zip' and trashed = false",
            orderBy=orderBy,
            pageSize=pageSize,
            fields=fields
        ).execute()

        files = results.get("files", [])
        if not files:
            print("ZIP архивы не найдены в папке Takeout")
            return None

        def parse_part_number(name):
            """Извлечь номер части из имени файла.
            takeout-20260603T112901Z-001.zip     -> (timestamp, 1)
            takeout-20260603T112901Z-3-001.zip   -> (timestamp, 3)
            """
            match = re.search(r"takeout-(\w+)-(?:(\d+)-)?001\.zip", name)
            if match:
                timestamp = match.group(1)
                part = int(match.group(2)) if match.group(2) else 1
                return (timestamp, part)
            return ("", 0)

        # Сортируем по timestamp desc, затем по номеру части desc
        files.sort(key=lambda f: parse_part_number(f["name"]), reverse=True)

        latest = files[0]
        print(f"Найден архив: {latest['name']}")
        print(f"  Дата:   {latest['createdTime']}")
        print(f"  Размер: {int(latest['size']) / 1024 / 1024:.1f} MB")

        return latest["id"]

    def listFolder(self, folder_id):
        """Показать всё содержимое папки."""
        result = self.drive.files().list(
            q=f"'{folder_id}' in parents and trashed = false",
            fields="files(id, name, mimeType, createdTime)"
        ).execute()
        files = result.get("files", [])
        print(f"\nСодержимое папки ({len(files)} файлов):")
        for f in files:
            print(f"  [{f['mimeType']}]  {f['name']}")
        return files
    
    def download(self, file_id, dest_path):
        """Скачать файл с Google Drive."""
        request = self.drive.files().get_media(fileId=file_id)
        with io.FileIO(dest_path, "wb") as fh:
            downloader = MediaIoBaseDownload(fh, request)
            done = False
            while not done:
                status, done = downloader.next_chunk()
                print(f"Скачивание: {int(status.progress() * 100)}%")