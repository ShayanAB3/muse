from command.parser.subparsers.sub_parser import SubParser

class Auth(SubParser):
    def config(self, subParser):
        auth_parser = subParser.add_parser(
            "auth",
            help="ADB wifi auth operation"
        )

        auth_parser.add_argument(
            "ip_and_port",
            help="Example: 192.168.1.28:38113"
        )