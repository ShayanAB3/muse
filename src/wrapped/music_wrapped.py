import csv
from src.models.music import Music
from src.config import Config

COL_ID = "Идентификатор видео"
COL_TITLE = "Song Title"
COL_ALBUM = "Album Title"

class MusicWrapped:
    def parseMusicCsv(self) -> list[Music]:
        try:
            with open(Config.PATH_LISTS_MUSICS, newline='', encoding='utf-8') as f:
                return list(self._iterMusic(csv.DictReader(f)))
        except FileNotFoundError:
            raise FileNotFoundError(f"CSV not found: {Config.PATH_LISTS_MUSICS}")
        except KeyError as e:
            raise ValueError(f"Missing column in CSV: {e}")
    
    def _iterMusic(self, reader: csv.DictReader):
        for row in reader:
            if not row[COL_ID].strip() or not row[COL_TITLE].strip():
                continue
            yield Music(
                id=row[COL_ID].strip(),
                title=row[COL_TITLE].strip(),
                artist=", ".join(self._parseArtists(row)),
            )

    def _parseArtists(self, row: dict) -> list[str]:
        return [
            row[f"Artist Name {i}"].strip()
            for i in range(1, 4)
            if row.get(f"Artist Name {i}", "").strip()
        ]

def get_music_wrapped():
    return MusicWrapped()