import argparse

from url_keeper import __version__


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="urlkeeper", description="URL Keeper command line")
    parser.add_argument("--version", action="version", version=f"urlkeeper {__version__}")
    parser.parse_args(argv)
    parser.print_help()
    return 0
