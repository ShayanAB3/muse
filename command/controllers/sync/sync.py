from pathlib import Path

from command.controllers.controller import Controller
from src.log.logger import Logger
from src.directory_reader.directory_reader import DirectoryReader
from src.config import Config
from src.adb.adb import ADB

logger = Logger.get(__name__)

class Sync(Controller):
    command = "sync"
    def execute(self, args):
        try:
            logger.info("Starting sync operation...")
            logger.info("Start read dir:" + Config.PATH_DOWNLOADS)
            directory_reader = DirectoryReader()
            music_files = directory_reader.get_files_in_directory()
            logger.info("Started send file your phone")
            adb = ADB()
            adb.mkdir(args.path)
            path = Path(Config.PATH_DOWNLOADS)
            for music in music_files:
                full_path = path / music
                if adb.shell(args.path, music):
                    logger.warning(f"Music {music} has beed added")
                    continue

                try:
                    adb.push(str(full_path), args.path)
                    logger.info(f"Music {full_path} has beed added")
                except Exception as e:
                    logger.error(f"Error in auth operation: {str(e)}")

            logger.info("Sync operation completed successfully")
            return 0
        except Exception as e:
            logger.error(f"Error in auth operation: {str(e)}")
            return 1