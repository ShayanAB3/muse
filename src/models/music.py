from dataclasses import dataclass

@dataclass
class Music:
    id: str
    title: str
    artist: str

    def get_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "artist": self.artist,
            "thumbnail": f"https://img.youtube.com/vi/{self.id}/hqdefault.jpg"
        }
