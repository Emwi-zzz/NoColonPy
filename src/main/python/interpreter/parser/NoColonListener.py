# Generated from src/main/antlr/NoColon.g4 by ANTLR 4.13.1
from antlr4 import *
if "." in __name__:
    from .NoColonParser import NoColonParser
else:
    from NoColonParser import NoColonParser

# This class defines a complete listener for a parse tree produced by NoColonParser.
class NoColonListener(ParseTreeListener):

    # Enter a parse tree produced by NoColonParser#program.
    def enterProgram(self, ctx:NoColonParser.ProgramContext):
        pass

    # Exit a parse tree produced by NoColonParser#program.
    def exitProgram(self, ctx:NoColonParser.ProgramContext):
        pass


    # Enter a parse tree produced by NoColonParser#statement.
    def enterStatement(self, ctx:NoColonParser.StatementContext):
        pass

    # Exit a parse tree produced by NoColonParser#statement.
    def exitStatement(self, ctx:NoColonParser.StatementContext):
        pass


    # Enter a parse tree produced by NoColonParser#variableAssignment.
    def enterVariableAssignment(self, ctx:NoColonParser.VariableAssignmentContext):
        pass

    # Exit a parse tree produced by NoColonParser#variableAssignment.
    def exitVariableAssignment(self, ctx:NoColonParser.VariableAssignmentContext):
        pass


    # Enter a parse tree produced by NoColonParser#ifStatement.
    def enterIfStatement(self, ctx:NoColonParser.IfStatementContext):
        pass

    # Exit a parse tree produced by NoColonParser#ifStatement.
    def exitIfStatement(self, ctx:NoColonParser.IfStatementContext):
        pass


    # Enter a parse tree produced by NoColonParser#whileStatement.
    def enterWhileStatement(self, ctx:NoColonParser.WhileStatementContext):
        pass

    # Exit a parse tree produced by NoColonParser#whileStatement.
    def exitWhileStatement(self, ctx:NoColonParser.WhileStatementContext):
        pass


    # Enter a parse tree produced by NoColonParser#functionDeclaration.
    def enterFunctionDeclaration(self, ctx:NoColonParser.FunctionDeclarationContext):
        pass

    # Exit a parse tree produced by NoColonParser#functionDeclaration.
    def exitFunctionDeclaration(self, ctx:NoColonParser.FunctionDeclarationContext):
        pass


    # Enter a parse tree produced by NoColonParser#parameterList.
    def enterParameterList(self, ctx:NoColonParser.ParameterListContext):
        pass

    # Exit a parse tree produced by NoColonParser#parameterList.
    def exitParameterList(self, ctx:NoColonParser.ParameterListContext):
        pass


    # Enter a parse tree produced by NoColonParser#parameter.
    def enterParameter(self, ctx:NoColonParser.ParameterContext):
        pass

    # Exit a parse tree produced by NoColonParser#parameter.
    def exitParameter(self, ctx:NoColonParser.ParameterContext):
        pass


    # Enter a parse tree produced by NoColonParser#returnStatement.
    def enterReturnStatement(self, ctx:NoColonParser.ReturnStatementContext):
        pass

    # Exit a parse tree produced by NoColonParser#returnStatement.
    def exitReturnStatement(self, ctx:NoColonParser.ReturnStatementContext):
        pass


    # Enter a parse tree produced by NoColonParser#block.
    def enterBlock(self, ctx:NoColonParser.BlockContext):
        pass

    # Exit a parse tree produced by NoColonParser#block.
    def exitBlock(self, ctx:NoColonParser.BlockContext):
        pass


    # Enter a parse tree produced by NoColonParser#AndExpr.
    def enterAndExpr(self, ctx:NoColonParser.AndExprContext):
        pass

    # Exit a parse tree produced by NoColonParser#AndExpr.
    def exitAndExpr(self, ctx:NoColonParser.AndExprContext):
        pass


    # Enter a parse tree produced by NoColonParser#FunctionCallExpr.
    def enterFunctionCallExpr(self, ctx:NoColonParser.FunctionCallExprContext):
        pass

    # Exit a parse tree produced by NoColonParser#FunctionCallExpr.
    def exitFunctionCallExpr(self, ctx:NoColonParser.FunctionCallExprContext):
        pass


    # Enter a parse tree produced by NoColonParser#MulDivExpr.
    def enterMulDivExpr(self, ctx:NoColonParser.MulDivExprContext):
        pass

    # Exit a parse tree produced by NoColonParser#MulDivExpr.
    def exitMulDivExpr(self, ctx:NoColonParser.MulDivExprContext):
        pass


    # Enter a parse tree produced by NoColonParser#EqualityExpr.
    def enterEqualityExpr(self, ctx:NoColonParser.EqualityExprContext):
        pass

    # Exit a parse tree produced by NoColonParser#EqualityExpr.
    def exitEqualityExpr(self, ctx:NoColonParser.EqualityExprContext):
        pass


    # Enter a parse tree produced by NoColonParser#ComparisonExpr.
    def enterComparisonExpr(self, ctx:NoColonParser.ComparisonExprContext):
        pass

    # Exit a parse tree produced by NoColonParser#ComparisonExpr.
    def exitComparisonExpr(self, ctx:NoColonParser.ComparisonExprContext):
        pass


    # Enter a parse tree produced by NoColonParser#PrimaryExpr.
    def enterPrimaryExpr(self, ctx:NoColonParser.PrimaryExprContext):
        pass

    # Exit a parse tree produced by NoColonParser#PrimaryExpr.
    def exitPrimaryExpr(self, ctx:NoColonParser.PrimaryExprContext):
        pass


    # Enter a parse tree produced by NoColonParser#NotExpr.
    def enterNotExpr(self, ctx:NoColonParser.NotExprContext):
        pass

    # Exit a parse tree produced by NoColonParser#NotExpr.
    def exitNotExpr(self, ctx:NoColonParser.NotExprContext):
        pass


    # Enter a parse tree produced by NoColonParser#AddSubExpr.
    def enterAddSubExpr(self, ctx:NoColonParser.AddSubExprContext):
        pass

    # Exit a parse tree produced by NoColonParser#AddSubExpr.
    def exitAddSubExpr(self, ctx:NoColonParser.AddSubExprContext):
        pass


    # Enter a parse tree produced by NoColonParser#OrExpr.
    def enterOrExpr(self, ctx:NoColonParser.OrExprContext):
        pass

    # Exit a parse tree produced by NoColonParser#OrExpr.
    def exitOrExpr(self, ctx:NoColonParser.OrExprContext):
        pass


    # Enter a parse tree produced by NoColonParser#argumentList.
    def enterArgumentList(self, ctx:NoColonParser.ArgumentListContext):
        pass

    # Exit a parse tree produced by NoColonParser#argumentList.
    def exitArgumentList(self, ctx:NoColonParser.ArgumentListContext):
        pass


    # Enter a parse tree produced by NoColonParser#ParenExpr.
    def enterParenExpr(self, ctx:NoColonParser.ParenExprContext):
        pass

    # Exit a parse tree produced by NoColonParser#ParenExpr.
    def exitParenExpr(self, ctx:NoColonParser.ParenExprContext):
        pass


    # Enter a parse tree produced by NoColonParser#IntLiteral.
    def enterIntLiteral(self, ctx:NoColonParser.IntLiteralContext):
        pass

    # Exit a parse tree produced by NoColonParser#IntLiteral.
    def exitIntLiteral(self, ctx:NoColonParser.IntLiteralContext):
        pass


    # Enter a parse tree produced by NoColonParser#TrueLiteral.
    def enterTrueLiteral(self, ctx:NoColonParser.TrueLiteralContext):
        pass

    # Exit a parse tree produced by NoColonParser#TrueLiteral.
    def exitTrueLiteral(self, ctx:NoColonParser.TrueLiteralContext):
        pass


    # Enter a parse tree produced by NoColonParser#FalseLiteral.
    def enterFalseLiteral(self, ctx:NoColonParser.FalseLiteralContext):
        pass

    # Exit a parse tree produced by NoColonParser#FalseLiteral.
    def exitFalseLiteral(self, ctx:NoColonParser.FalseLiteralContext):
        pass


    # Enter a parse tree produced by NoColonParser#IdentifierExpr.
    def enterIdentifierExpr(self, ctx:NoColonParser.IdentifierExprContext):
        pass

    # Exit a parse tree produced by NoColonParser#IdentifierExpr.
    def exitIdentifierExpr(self, ctx:NoColonParser.IdentifierExprContext):
        pass



del NoColonParser