import argparse
from cli.registry import command_registry


def build_parser():
    parser = argparse.ArgumentParser(description="CLI de gestión")

    subparsers = parser.add_subparsers(dest="command", required=True)

    for name, meta in command_registry.all().items():
        sub = subparsers.add_parser(name, help=meta["help"])

        if meta.get("has_file"):
            sub.add_argument(
                "file",
                nargs="?",
                default=None,
                help="Archivo a procesar (opcional)"
            )

        sub.set_defaults(func=meta["handler"])

    return parser
