import unittest
from antlr4 import InputStream, CommonTokenStream
from antlr4.error.ErrorListener import ErrorListener
from src.main.python.interpreter.parser.NoColonLexer import NoColonLexer
from src.main.python.interpreter.parser.NoColonParser import NoColonParser
from src.main.python.interpreter.parser.program_mapper import to_ast_program
from src.main.python.interpreter.ast.ast_nodes import (
    Statement, Assignment, If, While, FunctionDecl, Return, Block,
    Expression, Literal, Variable, UnaryOp, BinaryOp, Call
)

class ThrowingErrorListener(ErrorListener):
    def syntaxError(self, recognizer, offendingSymbol, line, column, msg, e):
        raise Exception(f"Syntax error at {line}:{column}: {msg}")

class ProgramMapperTest(unittest.TestCase):
    def parse_program(self, source: str) -> NoColonParser.ProgramContext:
        lexer = NoColonLexer(InputStream(source))
        parser = NoColonParser(CommonTokenStream(lexer))
        
        error_listener = ThrowingErrorListener()
        lexer.removeErrorListeners()
        parser.removeErrorListeners()
        lexer.addErrorListener(error_listener)
        parser.addErrorListener(error_listener)
        
        return parser.program()

    def ast_of(self, source: str) -> list:
        return to_ast_program(self.parse_program(source))

    def test_empty_program_maps_to_empty_ast(self):
        source = ""
        expected = []
        self.assertEqual(expected, self.ast_of(source))

    def test_assignment_with_arithmetic_expression_maps_to_ast(self):
        source = "x = 1 + 2 * 3"
        expected = [
            Assignment(
                name="x",
                expression=BinaryOp(
                    left=Literal(1),
                    op="+",
                    right=BinaryOp(
                        left=Literal(2),
                        op="*",
                        right=Literal(3)
                    )
                )
            )
        ]
        self.assertEqual(expected, self.ast_of(source))

    def test_if_else_statement_maps_to_ast(self):
        source = "if x < 10 then {y = 1 return y} else y = 2"
        expected = [
            If(
                condition=BinaryOp(
                    left=Variable("x"),
                    op="<",
                    right=Literal(10)
                ),
                thenBranch=[
                    Assignment(
                        name="y",
                        expression=Literal(1)
                    ),
                    Return(
                        expression=Variable("y")
                    )
                ],
                elseBranch=[
                    Assignment(
                        name="y",
                        expression=Literal(2)
                    )
                ]
            )
        ]
        self.assertEqual(expected, self.ast_of(source))

    def test_while_statement_maps_to_ast(self):
        source = "while x > 0 do x = x - 1"
        expected = [
            While(
                condition=BinaryOp(
                    left=Variable("x"),
                    op=">",
                    right=Literal(0)
                ),
                body=[
                    Assignment(
                        name="x",
                        expression=BinaryOp(
                            left=Variable("x"),
                            op="-",
                            right=Literal(1)
                        )
                    )
                ]
            )
        ]
        self.assertEqual(expected, self.ast_of(source))

    def test_function_declaration_maps_to_ast(self):
        source = "fun add(a, b) { result = a + b, return result }"
        expected = [
            FunctionDecl(
                name="add",
                parameters=["a", "b"],
                body=[
                    Assignment(
                        name="result",
                        expression=BinaryOp(
                            left=Variable("a"),
                            op="+",
                            right=Variable("b")
                        )
                    ),
                    Return(
                        expression=Variable("result")
                    )
                ]
            )
        ]
        self.assertEqual(expected, self.ast_of(source))

    def test_function_call_expression_maps_to_ast(self):
        source = "result = add(1, x)"
        expected = [
            Assignment(
                name="result",
                expression=Call(
                    functionName="add",
                    arguments=[
                        Literal(1),
                        Variable("x")
                    ]
                )
            )
        ]
        self.assertEqual(expected, self.ast_of(source))

    def test_boolean_and_logical_expressions_map_to_ast(self):
        source = "valid = true && !false"
        expected = [
            Assignment(
                name="valid",
                expression=BinaryOp(
                    left=Literal(1),
                    op="&&",
                    right=UnaryOp(
                        op="!",
                        right=Literal(0)
                    )
                )
            )
        ]
        self.assertEqual(expected, self.ast_of(source))

    def test_multiple_top_level_statements_map_to_ast_in_order(self):
        source = "x = 1\ny = x + 2\nreturn y"
        expected = [
            Assignment(
                name="x",
                expression=Literal(1)
            ),
            Assignment(
                name="y",
                expression=BinaryOp(
                    left=Variable("x"),
                    op="+",
                    right=Literal(2)
                )
            ),
            Return(
                expression=Variable("y")
            )
        ]
        self.assertEqual(expected, self.ast_of(source))

    def test_recursive_function_and_repeated_calls_map_to_ast(self):
        source = "fun fact_rec(n) { if n <= 0 then return 1 else return n * fact_rec(n - 1) }\na = fact_rec(5)\na = fact_rec(4)"
        expected = [
            FunctionDecl(
                name="fact_rec",
                parameters=["n"],
                body=[
                    If(
                        condition=BinaryOp(
                            left=Variable("n"),
                            op="<=",
                            right=Literal(0)
                        ),
                        thenBranch=[
                            Return(
                                expression=Literal(1)
                            )
                        ],
                        elseBranch=[
                            Return(
                                expression=BinaryOp(
                                    left=Variable("n"),
                                    op="*",
                                    right=Call(
                                        functionName="fact_rec",
                                        arguments=[
                                            BinaryOp(
                                                left=Variable("n"),
                                                op="-",
                                                right=Literal(1)
                                            )
                                        ]
                                    )
                                )
                            )
                        ]
                    )
                ]
            ),
            Assignment(
                name="a",
                expression=Call(
                    functionName="fact_rec",
                    arguments=[Literal(5)]
                )
            ),
            Assignment(
                name="a",
                expression=Call(
                    functionName="fact_rec",
                    arguments=[Literal(4)]
                )
            )
        ]
        self.assertEqual(expected, self.ast_of(source))

if __name__ == '__main__':
    unittest.main()
