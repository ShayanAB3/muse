from abc import ABC, abstractmethod
from argparse import _SubParsersAction, ArgumentParser

class SubParser(ABC):
    @abstractmethod
    def config(self, subParser:_SubParsersAction):
        pass