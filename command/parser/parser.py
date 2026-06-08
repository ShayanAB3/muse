from argparse import RawDescriptionHelpFormatter, ArgumentParser

from command.parser.subparsers.download import Download
from command.parser.subparsers.recommendation import Recommendation
from command.parser.subparsers.auth import Auth
from command.parser.subparsers.sub_parser import SubParser
from command.parser.subparsers.sync import Sync

class Parser:
    prog="muse"
    description="Muse CLI - Music management command-line interface"
    formatter_class=RawDescriptionHelpFormatter

    epilog="""
    Examples:
      muse recommendation download   - Download recommended tracks
      muse recommendation upload     - Upload recommendations
      muse download <music_id>       - Download specific track by ID
      muse auth                      - ADB wifi auth operation
      muse sync                      - Sync is downloaded musics in authetcated phone
    """

    subParsers:list[SubParser] = [
        Download(),
        Recommendation(),
        Auth(),
        Sync()
    ]

    def create(self) -> ArgumentParser:
        """Create and configure argument parser"""
        parser = ArgumentParser(
            prog=self.prog,
            description=self.description,
            formatter_class=self.formatter_class,
            epilog=self.epilog
        )

        subparsers = parser.add_subparsers(dest="command", help="Available commands")

        for subParser in self.subParsers:
            subParser.config(subparsers)

        return parser