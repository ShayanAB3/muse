from command.controllers.controller import Controller
from command.controllers.recommendation.subcommand.recommendation_download import RecommendationDownload
from command.controllers.recommendation.subcommand.recommendation_upload import RecommendationUpload

class Recommendation(Controller):
    command = "recommendation"

    def __init__(self):
        super().__init__([
            RecommendationDownload(),
            RecommendationUpload()
        ])

    def execute(self, args):
        return 0