"""Privacy-preserving command line interface."""

from __future__ import annotations

import argparse
import getpass
import json
import sys

from . import __version__
from .analyzer import analyze


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Analyze password guessability locally; never stores passwords."
    )
    parser.add_argument(
        "--stdin", action="store_true", help="Read one password from standard input"
    )
    parser.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON results")
    parser.add_argument(
        "--user-input",
        action="append",
        default=[],
        help="Optional account-specific term (repeatable)",
    )
    parser.add_argument("--version", action="version", version=__version__)
    args = parser.parse_args()

    try:
        password = (
            sys.stdin.readline().rstrip("\r\n")
            if args.stdin
            else getpass.getpass("Password (input hidden): ")
        )
        result = analyze(password, args.user_input)
    except (ValueError, EOFError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    if args.as_json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f"Strength: {result['label']} ({result['score']}/4)")
        print(f"Length: {result['length']} characters")
        print(f"Detected patterns: {', '.join(result['patterns']) or 'none'}")
        if result["warning"]:
            print(f"Warning: {result['warning']}")
        for suggestion in result["suggestions"]:
            print(f"- {suggestion}")
        print("\nThis is a guessability estimate, not a guarantee or a password-storage mechanism.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
