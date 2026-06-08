import zipfile

class UnZip:
    def extract(zipPath: str, destPath: str):
        """Извлечь music library songs.csv из архива Takeout."""
        with zipfile.ZipFile(zipPath, "r") as z:
            matched = None
            for name in z.namelist():
                if "music library songs.csv" in name:
                    matched = name
                    break

            if not matched:
                print("music library songs.csv не найден в архиве")
                return None

            print(f"Извлекаю: {matched}")
            with z.open(matched) as f:
                content = f.read().decode("utf-8")

            # Сохранить на диск
            with open(destPath, "w", encoding="utf-8") as out:
                out.write(content)

            print(f"Сохранено: {destPath}")
            return destPath