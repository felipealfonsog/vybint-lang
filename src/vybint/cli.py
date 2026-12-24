"""Command line interface for syntax inspection."""
import argparse
import json
from dataclasses import asdict
from pathlib import Path
import sys
from . import __version__
from .lexer import SyntaxFailure, lex
from .parser import parse


def main(argv=None):
    cli = argparse.ArgumentParser(prog="vybint", description="Experimental VYBINT syntax frontend")
    cli.add_argument("--version", action="version", version=__version__)
    cmds = cli.add_subparsers(dest="command", required=True)
    for cmd, help_text in [("parse", "print JSON AST"), ("tokens", "print JSON tokens"),
                           ("check", "check syntax only; no semantic verification")]:
        sub = cmds.add_parser(cmd, help=help_text)
        sub.add_argument("file", type=Path)
    args = cli.parse_args(argv)
    try:
        source = args.file.read_text(encoding="utf-8")
        if args.command == "tokens":
            print(json.dumps([asdict(t) for t in lex(source)], indent=2, ensure_ascii=True))
        else:
            ast = parse(source)
            if args.command == "parse":
                print(json.dumps(ast, indent=2, ensure_ascii=True))
            else:
                print(f"{args.file}: syntax OK (semantic verification not implemented)")
    except SyntaxFailure as exc:
        print(f"{args.file}:{exc}", file=sys.stderr)
        return 1
    except (OSError, UnicodeError) as exc:
        print(f"{args.file}: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
