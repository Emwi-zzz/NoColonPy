from typing import List
from .NoColonParser import NoColonParser
from ..ast.ast_nodes import Statement, Assignment, If, While, FunctionDecl, Return, Block
from ..log.error import UnknownStatementError
from ..log.nclog import nclog
from .expression_mapper import to_ast_expression

def to_ast_statement(ctx: NoColonParser.StatementContext) -> Statement:
    if ctx.variableAssignment() is not None:
        return to_ast_variable_assignment(ctx.variableAssignment())
    elif ctx.ifStatement() is not None:
        return to_ast_if_statement(ctx.ifStatement())
    elif ctx.whileStatement() is not None:
        return to_ast_while_statement(ctx.whileStatement())
    elif ctx.functionDeclaration() is not None:
        return to_ast_function_declaration(ctx.functionDeclaration())
    elif ctx.returnStatement() is not None:
        return to_ast_return_statement(ctx.returnStatement())
    elif ctx.block() is not None:
        return Block(statements=to_ast_block(ctx.block()))
    else:
        nclog(UnknownStatementError(ctx.getText()))
        return Block(statements=[])

def to_statement_list(ctx: NoColonParser.StatementContext) -> List[Statement]:
    if ctx.block() is not None:
        return to_ast_block(ctx.block())
    else:
        return [to_ast_statement(ctx)]

def to_ast_variable_assignment(ctx: NoColonParser.VariableAssignmentContext) -> Assignment:
    return Assignment(
        name=ctx.IDENTIFIER().getText(),
        expression=to_ast_expression(ctx.expression())
    )

def to_ast_if_statement(ctx: NoColonParser.IfStatementContext) -> If:
    statements = ctx.statement()
    
    then_branch = to_statement_list(statements[0])
    else_branch = None
    if len(statements) > 1:
        else_branch = to_statement_list(statements[1])
        
    return If(
        condition=to_ast_expression(ctx.expression()),
        thenBranch=then_branch,
        elseBranch=else_branch
    )

def to_ast_while_statement(ctx: NoColonParser.WhileStatementContext) -> While:
    return While(
        condition=to_ast_expression(ctx.expression()),
        body=to_ast_block(ctx.block())
    )

def to_ast_function_declaration(ctx: NoColonParser.FunctionDeclarationContext) -> FunctionDecl:
    parameters = []
    param_list_ctx = ctx.parameterList()
    if param_list_ctx is not None:
        parameters = [param.IDENTIFIER().getText() for param in param_list_ctx.parameter()]
        
    return FunctionDecl(
        name=ctx.IDENTIFIER().getText(),
        parameters=parameters,
        body=to_ast_block(ctx.block())
    )

def to_ast_return_statement(ctx: NoColonParser.ReturnStatementContext) -> Return:
    return Return(
        expression=to_ast_expression(ctx.expression())
    )

def to_ast_block(ctx: NoColonParser.BlockContext) -> List[Statement]:
    return [to_ast_statement(s) for s in ctx.statement()]
