import yt_dlp
import os
import requests

from mutagen.mp3 import MP3
from mutagen.id3 import ID3, APIC

from src.config import Config


class YTDlp:
    def __init__(self):
        self.output_dir = Config.PATH_DOWNLOADS
        os.makedirs(self.output_dir, exist_ok=True)

    def download(self, music_id: str) -> str:
        url = f"https://www.youtube.com/watch?v={music_id}"

        output_path = os.path.join(
            self.output_dir,
            f"%(title)s - {music_id}.%(ext)s"
        )

        ydl_opts = {
            "format": "bestaudio/best",
            "outtmpl": output_path,
            "postprocessors": [{
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "192"
            }],
        }

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(
                url,
                download=True
            )

            filename = ydl.prepare_filename(info)

            mp3_path = (
                os.path.splitext(filename)[0]
                + ".mp3"
            )

            # использовать thumbnail от yt-dlp
            thumbnail_url = info.get("thumbnail")

            if thumbnail_url:
                self.set_thumbnail_from_url(
                    mp3_path,
                    thumbnail_url
                )

            return mp3_path

    def set_thumbnail_from_url(
        self,
        mp3_path: str,
        image_url: str
    ):
        response = requests.get(image_url)
        response.raise_for_status()

        audio = MP3(
            mp3_path,
            ID3=ID3
        )

        try:
            audio.add_tags()
        except Exception:
            pass

        # удалить старую обложку
        audio.tags.delall("APIC")

        audio.tags.add(
            APIC(
                encoding=3,
                mime="image/jpeg",
                type=3,
                desc="Cover",
                data=response.content
            )
        )

        audio.save(v2_version=3)