"""Recursive-descent declaration parser with Pratt expression parsing.

AST nodes are JSON-compatible dictionaries. This module does not type-check,
execute a program, resolve natural-language intent, or invoke a model.
"""
from .lexer import Token, SyntaxFailure, lex

BINDING = {"or": 1, "and": 2, "==": 3, "!=": 3, "<": 4, ">": 4,
           "<=": 4, ">=": 4, "+": 5, "-": 5, "*": 6, "/": 6}
TYPES = {"text", "integer", "decimal", "boolean"}
COMPARISONS = {"<", ">", "<=", ">=", "==", "!="}


def node(kind: str, token: Token, **fields):
    return {"kind": kind, "location": {"line": token.line, "column": token.column}, **fields}


class Parser:
    def __init__(self, tokens: list[Token]):
        self.tokens, self.index = tokens, 0

    @property
    def current(self):
        return self.tokens[self.index]

    def take(self):
        token = self.current
        if token.kind != "EOF":
            self.index += 1
        return token

    def accept(self, kind):
        return self.take() if self.current.kind == kind else None

    def expect(self, kind):
        token = self.accept(kind)
        if token is None:
            self.fail(f"expected {kind!r}, found {self.current.kind!r}")
        return token

    def fail(self, message):
        raise SyntaxFailure(message, self.current.line, self.current.column)

    def block(self, parse_item):
        self.expect("{")
        items = []
        while self.current.kind != "}":
            if self.current.kind == "EOF":
                self.fail("unterminated block; expected '}'")
            items.append(parse_item())
        self.expect("}")
        return items

    def type_name(self):
        if self.current.kind in TYPES or self.current.kind == "IDENT":
            return self.take().value
        self.fail("expected primitive or named type")

    def parse(self):
        start = self.expect("app")
        name = self.expect("IDENT").value
        declarations = self.block(self.declaration)
        self.expect("EOF")
        return node("app", start, name=name, declarations=declarations)

    def declaration(self):
        token = self.take()
        if token.kind == "intent":
            value = self.expect("STRING").value
            self.expect(";")
            return node("intent", token, text=value)
        if token.kind == "entity":
            name = self.expect("IDENT").value
            return node("entity", token, name=name, fields=self.block(self.field))
        if token.kind == "behavior":
            name = self.expect("IDENT").value
            self.expect("(")
            parameters = []
            if self.current.kind != ")":
                parameters.append(self.parameter())
                while self.accept(","):
                    parameters.append(self.parameter())
            self.expect(")")
            result = self.type_name() if self.accept("->") else None
            return node("behavior", token, name=name, parameters=parameters,
                        result=result, statements=self.block(self.statement))
        if token.kind in {"interface", "constraint"}:
            fn = self.property if token.kind == "interface" else self.constraint
            return node(token.kind, token, items=self.block(fn))
        raise SyntaxFailure(f"unexpected declaration {token.kind!r}", token.line, token.column)

    def parameter(self):
        t = self.expect("IDENT")
        self.expect(":")
        return node("parameter", t, name=t.value, type=self.type_name())

    def field(self):
        t = self.expect("IDENT")
        self.expect(":")
        typ = self.type_name()
        restriction = None
        if self.current.kind in COMPARISONS:
            op = self.take()
            restriction = node("restriction", op, operator=op.value, value=self.expr())
        self.expect(";")
        return node("field", t, name=t.value, type=typ, restriction=restriction)

    def property(self):
        t = self.expect("IDENT")
        self.expect(":")
        value = self.expr()
        self.expect(";")
        return node("property", t, name=t.value, value=value)

    def constraint(self):
        t = self.expect("require")
        value = self.expect("STRING").value
        self.expect(";")
        return node("policy_intent", t, text=value)

    def statement(self):
        t = self.current
        if t.kind in {"require", "ensure", "emit", "return"}:
            self.take()
            value = self.expr()
            self.expect(";")
            return node(t.kind, t, value=value)
        if t.kind == "infer":
            self.take()
            request = self.expect("STRING").value
            self.expect(";")
            return node("infer", t, text=request)
        target = self.path()
        if self.current.kind not in {"=", "+=", "-="}:
            self.fail("expected assignment operator")
        operator = self.take().value
        value = self.expr()
        self.expect(";")
        return node("assignment", t, target=target, operator=operator, value=value)

    def path(self):
        t = self.expect("IDENT")
        parts = [t.value]
        while self.accept("."):
            parts.append(self.expect("IDENT").value)
        return node("path", t, parts=parts)

    def expr(self, minimum=1):
        t = self.current
        if t.kind in {"-", "not"}:
            self.take()
            left = node("unary", t, operator=t.value, operand=self.expr(7))
        elif self.accept("("):
            left = self.expr()
            self.expect(")")
        elif t.kind == "IDENT":
            left = self.path()
        elif t.kind in {"NUMBER", "STRING", "true", "false"}:
            self.take()
            # Preserve numeric lexemes: no premature floating-point coercion.
            if t.kind == "NUMBER":
                typ = "decimal" if "." in t.value else "integer"
                value = t.value
            elif t.kind == "STRING":
                typ, value = "text", t.value
            else:
                typ, value = "boolean", t.kind == "true"
            left = node("literal", t, type=typ, value=value)
        else:
            self.fail(f"expected expression, found {t.kind!r}")
        while BINDING.get(self.current.kind, 0) >= minimum:
            op = self.take()
            right = self.expr(BINDING[op.kind] + 1)
            left = node("binary", op, operator=op.value, left=left, right=right)
        return left


def parse(source: str):
    return Parser(lex(source)).parse()
