from command.parser.subparsers.sub_parser import SubParser

class Download(SubParser):
    def config(self, subParser):
        download_parser = subParser.add_parser(
            "download",
            help="Download specific track"
        )
        download_parser.add_argument(
            "music_id",
            help="Music ID to download"
        )