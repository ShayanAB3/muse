#!/usr/bin/env python3
"""
Muse CLI - Music management command-line interface
"""

import sys
from src.log.logger import Logger
from command.controllers.download.download import Download
from command.controllers.auth.auth import Auth
from command.controllers.recommendation.recommendation import Recommendation
from command.controllers.sync.sync import Sync
from command.parser.parser import Parser
from command.cmd import CMD
from command.controllers.test.test import Test

logger = Logger.get(__name__)


def main() -> int:
    """Main CLI entry point"""
    
    parser = Parser().create()
    args = parser.parse_args()
    
    try:
        if not args.command:
            parser.print_help()
            return 0

        list_controllers = [
            Download(),
            Auth(),
            Recommendation(),
            Sync(),
            Test()
        ]

        cmd = CMD(list_controllers,args, parser)
        return cmd.execute()
    
    except Exception as e:
        logger.error(f"Fatal error: {str(e)}")
        return 1


if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)
