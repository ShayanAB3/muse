from subprocess import run
from pathlib import Path
from src.log.logger import Logger

logger = Logger.get(__name__)

class Console:
    command = "adb"

    def execute(self, args:list[str]) -> tuple[str,int]:
        args_for_run = [self.command,*args]
        
        result = run(args_for_run, 
                     capture_output=True, 
                     text=True,
                     encoding="utf-8",
                     errors="replace"
                    )
        decorate_console = " ".join([Path(self.command).stem,*args])

        return  decorate_console + ": " + (result.stdout or result.stderr), result.returncode