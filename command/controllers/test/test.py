from command.controllers.controller import Controller
from src.config import Config
from pathlib import Path

class Test(Controller):
    command = "test"
    def execute(self, args):
        print("BASE_DIR:", Config.BASE_DIR)
        print("ADB PATH:", Config.ADB_PATH_EXE)
        print("EXISTS:", Path(Config.ADB_PATH_EXE).exists())
        return 0