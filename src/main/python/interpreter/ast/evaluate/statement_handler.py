from ..ast_nodes import Statement, If, While, Return, Assignment, FunctionDecl, Block
from ...environment.environment import Environment
from .expression_handler import ExpressionHandler
from .return_signal import ReturnSignal

class StatementHandler:
    @staticmethod
    def execute(statement: Statement, environment: Environment) -> None:
        if isinstance(statement, If):
            StatementHandler.execute_if(statement, environment)
        elif isinstance(statement, While):
            StatementHandler.execute_while(statement, environment)
        elif isinstance(statement, Return):
            StatementHandler.execute_return(statement, environment)
        elif isinstance(statement, Assignment):
            StatementHandler.execute_assignment(statement, environment)
        elif isinstance(statement, FunctionDecl):
            StatementHandler.execute_function_decl(statement, environment)
        elif isinstance(statement, Block):
            StatementHandler.execute_block(statement, environment)

    @staticmethod
    def execute_if(statement: If, environment: Environment) -> None:
        if ExpressionHandler.evaluate(statement.condition, environment) != 0:
            for s in statement.thenBranch:
                StatementHandler.execute(s, environment)
        else:
            if statement.elseBranch is not None:
                for s in statement.elseBranch:
                    StatementHandler.execute(s, environment)

    @staticmethod
    def execute_while(statement: While, environment: Environment) -> None:
        while ExpressionHandler.evaluate(statement.condition, environment) != 0:
            for s in statement.body:
                StatementHandler.execute(s, environment)

    @staticmethod
    def execute_return(statement: Return, environment: Environment) -> None:
        result = ExpressionHandler.evaluate(statement.expression, environment)
        raise ReturnSignal(result)

    @staticmethod
    def execute_assignment(statement: Assignment, environment: Environment) -> None:
        environment.set_variable(statement.name, ExpressionHandler.evaluate(statement.expression, environment))

    @staticmethod
    def execute_function_decl(statement: FunctionDecl, environment: Environment) -> None:
        environment.declare_function(statement)

    @staticmethod
    def execute_block(statement: Block, environment: Environment) -> None:
        for s in statement.statements:
            StatementHandler.execute(s, environment)
