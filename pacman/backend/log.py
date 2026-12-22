import sys


def info(message):
    print(f"[INFO] {message}", file=sys.stderr)


def warn(message):
    print(f"[WARNING] {message}", file=sys.stderr)


def error(message):
    print(f"[ERROR] {message}", file=sys.stderr)