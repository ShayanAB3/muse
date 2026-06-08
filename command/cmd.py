from command.controllers.controller import Controller
from argparse import Namespace, ArgumentParser
from src.log.logger import Logger

logger = Logger.get(__name__)

class CMD:
    def __init__(self, controllers:list[Controller],args: Namespace, parser: ArgumentParser):
        self.controllers = controllers
        self.args = args
        self.parser = parser

    def execute(self) -> int:
        controller = self._findController(
            self.controllers,
            self.args.command
        )

        if controller is None:
            logger.error(f"Unknown command: {self.args.command}")
            return 1


        if controller.subControllers:
            action_attr = f"{controller.command}_action"
            action = getattr(self.args, action_attr, None)

            if not action:
                self.parser.parse_args(
                    [controller.command, "-h"]
                )
                return 1

            controller = self._findController(
                controller.subControllers,
                action
            )

            if controller is None:
                print(f"Unknown action: {action}")
                return 1

        return controller.execute(self.args)

    def _findController(self,controllers: list[Controller],command: str) -> Controller | None:
        for controller in controllers:
            if controller.command == command:
                return controller

        return None