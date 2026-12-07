from pathlib import Path
from errors import ConfigError
from config.loader import load_config
import sys


def parse_arguments():
    if len(sys.argv) != 2:
        raise ConfigError("Usage: python3 pac-man.py <config.json>")

    config_file = Path(sys.argv[1])
    if not config_file.exists():
        raise ConfigError("File <config.json> not existe.")

    if not config_file.is_file():
        raise ConfigError("<config.json> is not a file.")

    if not config_file.suffix == ".json":
        raise ConfigError("The file most be a json file.")

    load_config(config_file)