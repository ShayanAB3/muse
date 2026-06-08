import os

from src.log.logger import Logger
from src.wrapped.music_wrapped import MusicWrapped
from src.recommendation.recommendation import Recommendation
from src.yt_dlp.yt_dlp import YTDlp
from argparse import Namespace
from command.controllers.controller import Controller

logger = Logger.get(__name__)

class RecommendationDownload(Controller):
    command = "download"

    def execute(self, args:Namespace) -> int:
        """Download recommended music tracks"""
        try:
            logger.info("Starting recommendation download...")
            
            # Get music list
            music_wrapped = MusicWrapped()
            musics_all = music_wrapped.parseMusicCsv()
            logger.info(f"Loaded {len(musics_all)} music tracks")
            
            # Get recommendations
            recommendation = Recommendation(musics_all)
            recommended_musics = recommendation.getRecommendationMusic(count=len(musics_all))
            logger.info(f"Selected {len(recommended_musics)} recommended tracks")
            
            # Download recommended tracks
            yt_dlp = YTDlp()
            for music in recommended_musics:
                if os.path.exists(f"musics/{music.title} - {music.id}.mp3"):
                    logger.warning(f"Already downloaded: {music.title} ({music.id})")
                    continue
                try:
                    file_path = yt_dlp.download(music.id)
                    logger.info(f"Downloaded recommendation: {music.title} ({music.id}) -> {file_path}")
                except Exception as e:
                    logger.error(f"Failed to download {music.title}: {str(e)}")
            
            logger.info("Recommendation download completed successfully")
            return 0
            
        except Exception as e:
            logger.error(f"Error in recommendation download: {str(e)}")
            return 1