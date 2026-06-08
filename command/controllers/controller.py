from __future__ import annotations

from abc import ABC, abstractmethod
from argparse import Namespace


class Controller(ABC):
    command: str

    def __init__(
        self,
        subControllers: list["Controller"] | None = None
    ):
        self.subControllers = subControllers or []

    @abstractmethod
    def execute(self, args: Namespace) -> int:
        pass