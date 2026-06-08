from command.parser.subparsers.sub_parser import SubParser


class Sync(SubParser):
    def config(self, subParser):
        parser = subParser.add_parser(
            "sync",
            help="Sync downloaded musics to authenticated phone"
        )

        parser.add_argument(
            "--path",
            type=str,
            default="/sdcard/Music",
            help="Path on phone where musics will be synced"
        )