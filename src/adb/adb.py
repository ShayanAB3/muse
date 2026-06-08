from src.adb.console import Console
from src.log.logger import Logger

logger = Logger.get(__name__)

class ADB:
    def __init__(self):
        self.console = Console()

    def devices(self):
        stdout, returncode = self.console.execute(["devices"])
        if returncode == 0:
            logger.info(stdout)
            return
        raise Exception(stdout,returncode)

    def pair(self, ip_and_port:str):
        stdout, returncode = self.console.execute(["pair", ip_and_port])
        if returncode == 0:
            logger.info(stdout)
            return
        raise Exception(stdout,returncode)

    def push(self, path:str, phone_path:str):
        stdout, returncode = self.console.execute(["push", path, phone_path])
        if returncode == 0:
            logger.info(stdout)
            return
        raise Exception(stdout,returncode)

    def shell(self, phone_path:str,filename: str) -> bool:
        stdout, returncode = self.console.execute(["shell", f'test -f "{phone_path}/{filename}"'])
        return returncode == 0

    def mkdir(self, path:str):
        stdout, returncode = self.console.execute(["shell", "mkdir", "-p", path])
        if returncode == 0:
            logger.info("Directory has been created: " + path)
            return
        raise Exception(stdout,returncode)