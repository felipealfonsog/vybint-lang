"""Tokenize VYBINT source with precise, one-based diagnostic positions."""
from dataclasses import dataclass
import json
import re


class SyntaxFailure(Exception):
    def __init__(self, message: str, line: int, column: int):
        self.line, self.column = line, column
        super().__init__(f"{line}:{column}: {message}")


@dataclass(frozen=True)
class Token:
    kind: str
    value: str
    line: int
    column: int


KEYWORDS = frozenset("""
app intent entity behavior interface constraint ensure require emit return
infer from text integer decimal boolean true false and or not
""".split())

PATTERN = re.compile(
    r'(?P<SPACE>[ \t\r\n]+)|(?P<COMMENT>//[^\n]*)|'
    r'(?P<STRING>"(?:[^"\\\x00-\x1f]|\\(?:["\\/bfnrt]|u[0-9a-fA-F]{4}))*")|'
    r'(?P<NUMBER>[0-9]+(?:\.[0-9]+)?)|(?P<IDENT>[A-Za-z_][A-Za-z_0-9]*)|'
    r'(?P<SYMBOL>==|!=|>=|<=|->|\+=|-=|[{}():;.,=+*/<>-])'
)


def lex(source: str) -> list[Token]:
    tokens = []
    pos = 0
    line = column = 1
    while pos < len(source):
        match = PATTERN.match(source, pos)
        if not match:
            raise SyntaxFailure(f"unexpected character {source[pos]!r}", line, column)
        kind, value = match.lastgroup, match.group()
        if kind not in {"SPACE", "COMMENT"}:
            if kind == "IDENT" and value in KEYWORDS:
                kind = value
            elif kind == "SYMBOL":
                kind = value
            elif kind == "STRING":
                value = json.loads(value)
            tokens.append(Token(kind, value, line, column))
        raw = match.group()
        if "\n" in raw:
            line += raw.count("\n")
            column = len(raw.rsplit("\n", 1)[1]) + 1
        else:
            column += len(raw)
        pos = match.end()
    tokens.append(Token("EOF", "", line, column))
    return tokens
