from src.log.logger import Logger
from argparse import Namespace
from command.controllers.controller import Controller

from src.adb.adb import ADB

logger = Logger.get(__name__)

class Auth(Controller):
    command = "auth"

    def execute(self, args: Namespace) -> int:
       """Send data or notifications"""
       try:
            logger.info("Starting auth operation...")
            ip_and_port = args.ip_and_port
            adb = ADB()
            print("Please write your code:")
            adb.pair(ip_and_port)
            logger.info("Auth operation completed successfully")
            return 0
       except Exception as e:
           logger.error(f"Error in auth operation: {str(e)}")
           return 1