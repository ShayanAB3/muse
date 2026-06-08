import logging
from rich.console import Console
from rich.logging import RichHandler
from rich.theme import Theme


class Logger:
    _initialized = False

    @classmethod
    def setup(cls, level: str = "INFO") -> None:
        if cls._initialized:
            return

        theme = Theme({
            "info": "cyan",
            "warning": "yellow",
            "error": "bold red",
            "critical": "bold white on red"
        })

        console = Console(theme=theme)

        logging.basicConfig(
            level=level.upper(),
            format="%(message)s",
            datefmt="[%H:%M:%S]",
            handlers=[
                RichHandler(
                    console=console,
                    rich_tracebacks=True,
                    show_path=False,
                    markup=True
                )
            ]
        )

        cls._initialized = True

    @classmethod
    def get(cls, name: str) -> logging.Logger:
        if not cls._initialized:
            cls.setup()

        return logging.getLogger(name)