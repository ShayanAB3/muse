from command.parser.subparsers.sub_parser import SubParser

class Recommendation(SubParser):
    def config(self, subParser):
        recommendation_parser = subParser.add_parser(
            "recommendation",
            help="Manage recommendations"
        )

        recommendation_subparsers = recommendation_parser.add_subparsers(
            dest="recommendation_action",
            help="Recommendation actions"
        )
        
        recommendation_subparsers.add_parser(
            "download",
            help="Download recommended tracks"
        )
        recommendation_subparsers.add_parser(
            "upload",
            help="Upload recommendations"
        )