from src.log.logger import Logger
from src.credentials.crendential import Crendential
from src.takeout.google_drive import GoogleDrive
from src.takeout.unzip import UnZip
from src.config import Config

from command.controllers.controller import Controller
from argparse import Namespace

logger = Logger.get(__name__)

class RecommendationUpload(Controller):
    command = "upload"

    def execute(self, args: Namespace) -> int:
        """Execute the recommendation upload command"""
        try:
            logger.info("Starting recommendation upload...")
            credential = Crendential()
            credsGoogleDrive = credential.getGoogleDrive()
            googleDrive = GoogleDrive(credsGoogleDrive)
            fileId = googleDrive.findLatestTakeout()
            if not fileId:
                logger.error("No takeout file found for upload")
                return 1
            zipPath = Config.TAKEOUT_ZIP_PATH
            logger.info(f"Downloading takeout file with ID: {fileId}")
            googleDrive.download(fileId,zipPath)
            
            UnZip.extract(zipPath, Config.PATH_LISTS_MUSICS)
            
            logger.info("Recommendation upload completed successfully")
            return 0
    
        except Exception as e:
            logger.error(f"Error in recommendation upload: {str(e)}")
            return 1