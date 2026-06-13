from .NoColonParser import NoColonParser
from ..ast.ast_nodes import Expression, Call, UnaryOp, BinaryOp, Literal, Variable
from ..log.error import UnknownExpressionError, UnknownPrimaryExpressionError
from ..log.nclog import nclog

def to_ast_expression(ctx: NoColonParser.ExpressionContext) -> Expression:
    if isinstance(ctx, NoColonParser.FunctionCallExprContext):
        arguments = []
        arg_list_ctx = ctx.argumentList()
        if arg_list_ctx is not None:
            arguments = [to_ast_expression(expr) for expr in arg_list_ctx.expression()]
        return Call(
            functionName=ctx.IDENTIFIER().getText(),
            arguments=arguments
        )

    elif isinstance(ctx, NoColonParser.PrimaryExprContext):
        return to_ast_primary(ctx.primary())

    elif isinstance(ctx, NoColonParser.NotExprContext):
        return UnaryOp(
            op=ctx.NOT().getText(),
            right=to_ast_expression(ctx.expression())
        )

    elif isinstance(ctx, NoColonParser.MulDivExprContext):
        if ctx.MULT() is not None:
            op = ctx.MULT().getText()
        elif ctx.DIV() is not None:
            op = ctx.DIV().getText()
        else:
            op = ctx.MOD().getText()
        return BinaryOp(
            left=to_ast_expression(ctx.expression(0)),
            op=op,
            right=to_ast_expression(ctx.expression(1))
        )

    elif isinstance(ctx, NoColonParser.AddSubExprContext):
        if ctx.PLUS() is not None:
            op = ctx.PLUS().getText()
        else:
            op = ctx.MINUS().getText()
        return BinaryOp(
            left=to_ast_expression(ctx.expression(0)),
            op=op,
            right=to_ast_expression(ctx.expression(1))
        )

    elif isinstance(ctx, NoColonParser.ComparisonExprContext):
        if ctx.LT() is not None:
            op = ctx.LT().getText()
        elif ctx.GT() is not None:
            op = ctx.GT().getText()
        elif ctx.LE() is not None:
            op = ctx.LE().getText()
        else:
            op = ctx.GE().getText()
        return BinaryOp(
            left=to_ast_expression(ctx.expression(0)),
            op=op,
            right=to_ast_expression(ctx.expression(1))
        )

    elif isinstance(ctx, NoColonParser.EqualityExprContext):
        if ctx.EQ() is not None:
            op = ctx.EQ().getText()
        else:
            op = ctx.NEQ().getText()
        return BinaryOp(
            left=to_ast_expression(ctx.expression(0)),
            op=op,
            right=to_ast_expression(ctx.expression(1))
        )

    elif isinstance(ctx, NoColonParser.AndExprContext):
        return BinaryOp(
            left=to_ast_expression(ctx.expression(0)),
            op=ctx.AND().getText(),
            right=to_ast_expression(ctx.expression(1))
        )

    elif isinstance(ctx, NoColonParser.OrExprContext):
        return BinaryOp(
            left=to_ast_expression(ctx.expression(0)),
            op=ctx.OR().getText(),
            right=to_ast_expression(ctx.expression(1))
        )

    else:
        nclog(UnknownExpressionError(ctx.getText()))
        return Literal(0)


def to_ast_primary(ctx: NoColonParser.PrimaryContext) -> Expression:
    if isinstance(ctx, NoColonParser.ParenExprContext):
        return to_ast_expression(ctx.expression())

    elif isinstance(ctx, NoColonParser.IntLiteralContext):
        return Literal(value=int(ctx.INTEGER_LITERAL().getText()))

    elif isinstance(ctx, NoColonParser.TrueLiteralContext):
        return Literal(value=1)

    elif isinstance(ctx, NoColonParser.FalseLiteralContext):
        return Literal(value=0)

    elif isinstance(ctx, NoColonParser.IdentifierExprContext):
        return Variable(name=ctx.IDENTIFIER().getText())

    else:
        nclog(UnknownPrimaryExpressionError(ctx.getText()))
        return Literal(0)
