import contextlib
import io
from pathlib import Path
import tempfile
import unittest
from vybint.lexer import lex, SyntaxFailure
from vybint.parser import parse
from vybint.cli import main

ROOT = Path(__file__).resolve().parents[1]


class LexerTests(unittest.TestCase):
    def test_tokens_locations(self):
        ts = lex('// hello\napp A {}')
        self.assertEqual((ts[0].kind, ts[0].line, ts[0].column), ('app', 2, 1))

    def test_keyword_boundary(self):
        self.assertEqual(lex('intentional')[0].kind, 'IDENT')

    def test_decimal_preserves_spelling(self):
        self.assertEqual(lex('12.00')[0].value, '12.00')

    def test_json_string(self):
        self.assertEqual(lex(r'"a\n\u03bb"')[0].value, 'a\nλ')

    def test_invalid_character(self):
        with self.assertRaisesRegex(SyntaxFailure, '2:1'):
            lex('app A\n@')

    def test_invalid_escape(self):
        with self.assertRaises(SyntaxFailure):
            lex(r'"\q"')


class ParserTests(unittest.TestCase):
    def body(self, statement):
        return parse(f'app X {{ behavior f() {{ {statement} }} }}')['declarations'][0]['statements'][0]

    def test_examples(self):
        for file in (ROOT / 'examples').glob('*.vybi'):
            with self.subTest(file=file.name):
                self.assertEqual(parse(file.read_text())['kind'], 'app')

    def test_precedence(self):
        expr = self.body('return 1 + 2 * 3;')['value']
        self.assertEqual(expr['operator'], '+')
        self.assertEqual(expr['right']['operator'], '*')

    def test_left_associative(self):
        expr = self.body('return 10 - 3 - 2;')['value']
        self.assertEqual(expr['left']['operator'], '-')

    def test_boolean_unary(self):
        expr = self.body('return not a or b and c;')['value']
        self.assertEqual(expr['operator'], 'or')
        self.assertEqual(expr['left']['operator'], 'not')
        self.assertEqual(expr['right']['operator'], 'and')

    def test_assignment(self):
        stmt = self.body('product.stock -= quantity;')
        self.assertEqual(stmt['target']['parts'], ['product', 'stock'])
        self.assertEqual(stmt['operator'], '-=')

    def test_infer_unresolved(self):
        self.assertEqual(self.body('infer "choose";')['kind'], 'infer')

    def test_missing_semicolon(self):
        with self.assertRaisesRegex(SyntaxFailure, "expected ';'"):
            parse('app A { intent "x" }')

    def test_trailing_input(self):
        with self.assertRaisesRegex(SyntaxFailure, "expected 'EOF'"):
            parse('app A {} app B {}')

    def test_unclosed_block(self):
        with self.assertRaisesRegex(SyntaxFailure, 'unterminated'):
            parse('app A {')

    def test_reserved_identifier(self):
        with self.assertRaises(SyntaxFailure):
            parse('app intent {}')

    def test_bad_assignment(self):
        with self.assertRaisesRegex(SyntaxFailure, 'assignment'):
            self.body('a + 1;')

    def test_empty_app(self):
        self.assertEqual(parse('app A {}')['declarations'], [])


class CLITests(unittest.TestCase):
    def test_check_good(self):
        with contextlib.redirect_stdout(io.StringIO()) as out:
            self.assertEqual(main(['check', str(ROOT / 'examples/calculator.vybi')]), 0)
        self.assertIn('syntax OK', out.getvalue())

    def test_check_bad(self):
        with tempfile.TemporaryDirectory() as directory:
            file = Path(directory) / 'bad.vybi'
            file.write_text('app X {')
            with contextlib.redirect_stderr(io.StringIO()) as err:
                self.assertEqual(main(['check', str(file)]), 1)
            self.assertIn('unterminated', err.getvalue())


if __name__ == '__main__':
    unittest.main()
