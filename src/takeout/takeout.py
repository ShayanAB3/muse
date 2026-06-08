class Takeout:
    

    def find_latest_takeout(drive):
        """Найти последний Takeout архив на Google Drive."""
        results = drive.files().list(
            q="name contains 'takeout' and mimeType='application/zip'",
            orderBy="createdTime desc",
            pageSize=5,
            fields="files(id, name, createdTime)"
        ).execute()

        files = results.get("files", [])
        if not files:
            print("Takeout архивы не найдены на Google Drive")
            return None

        latest = files[0]
        print(f"Найден архив: {latest['name']} ({latest['createdTime']})")
        return latest["id"]

    
    def download_file(drive, file_id, dest_path):
        """Скачать файл с Google Drive."""
        request = drive.files().get_media(fileId=file_id)
        with io.FileIO(dest_path, "wb") as fh:
            downloader = MediaIoBaseDownload(fh, request)
            done = False
            while not done:
                status, done = downloader.next_chunk()
                print(f"Скачивание: {int(status.progress() * 100)}%")