# main.py
import time
from cli.autoload import load_commands
from cli.parser import build_parser
from core.logging.logger_instance import logger

def main():
    load_commands()

    parser = build_parser()
    args = parser.parse_args()

    if not hasattr(args, "func"):
        parser.print_help()
        return

    start = time.time()

    try:
        args.func(args)
    finally:
        logger.info(f"Tiempo total: {time.time() - start:.2f}s")


if __name__ == "__main__":
    main()
