from typing import List
from .NoColonParser import NoColonParser
from ..ast.ast_nodes import Statement
from .statement_mapper import to_ast_statement

def to_ast_program(ctx: NoColonParser.ProgramContext) -> List[Statement]:
    return [to_ast_statement(s) for s in ctx.statement()]
