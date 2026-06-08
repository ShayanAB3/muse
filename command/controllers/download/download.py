import os

from src.log.logger import Logger
from src.yt_dlp.yt_dlp import YTDlp
from src.wrapped.music_wrapped import MusicWrapped

from argparse import Namespace

from command.controllers.controller import Controller

logger = Logger.get(__name__)

class Download(Controller):
    command = "download"
    
    def execute(self, args:Namespace) -> int:
        """Download a specific music track by ID"""
        music_id = args.music_id
        try:
            logger.info(f"Starting download for music ID: {music_id}")
                
            # Download the track
            yt_dlp = YTDlp()
            file_path = yt_dlp.download(music_id)
            
            if os.path.exists(file_path):
                logger.info(f"Successfully downloaded: {music_id} -> {file_path}")
                return 0
            else:
                logger.error(f"Download failed: file not found at {file_path}")
                return 1
                
        except Exception as e:
            logger.error(f"Error downloading music {music_id}: {str(e)}")
            return 1