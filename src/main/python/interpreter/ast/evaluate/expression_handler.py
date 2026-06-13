from ..ast_nodes import Expression, Literal, Variable, UnaryOp, BinaryOp, Call
from ...environment.environment import Environment
from ...log.nclog import nclog
from ...log.error import (
    UnknownVariableError, UnknownUnaryOperatorError,
    UnknownBinaryOperatorError, UnknownFunctionError
)
import math

class ExpressionHandler:
    @staticmethod
    def evaluate(expression: Expression, env: Environment) -> int:
        if isinstance(expression, Literal):
            return ExpressionHandler.evaluate_literal(expression, env)
        elif isinstance(expression, Variable):
            return ExpressionHandler.evaluate_variable(expression, env)
        elif isinstance(expression, UnaryOp):
            return ExpressionHandler.evaluate_unary_op(expression, env)
        elif isinstance(expression, BinaryOp):
            return ExpressionHandler.evaluate_binary_op(expression, env)
        elif isinstance(expression, Call):
            return ExpressionHandler.evaluate_call(expression, env)
        return 0

    @staticmethod
    def evaluate_literal(literal: Literal, env: Environment) -> int:
        return literal.value

    @staticmethod
    def evaluate_variable(variable: Variable, env: Environment) -> int:
        val = env.get_variable(variable.name)
        if val is None:
            nclog(UnknownVariableError(variable.name))
            return 0 # Should not reach here if nclog exits, but satisfies type checker
        return val

    @staticmethod
    def evaluate_unary_op(unary_op: UnaryOp, env: Environment) -> int:
        if unary_op.op == "!":
            return 1 if ExpressionHandler.evaluate(unary_op.right, env) == 0 else 0
        else:
            nclog(UnknownUnaryOperatorError(unary_op.op))
            return 0

    @staticmethod
    def evaluate_binary_op(binary_op: BinaryOp, env: Environment) -> int:
        op = binary_op.op
        left = binary_op.left
        right = binary_op.right
        
        # We need to emulate Kotlin's behavior for division (truncating towards zero)
        if op == "+":
            return ExpressionHandler.evaluate(left, env) + ExpressionHandler.evaluate(right, env)
        elif op == "-":
            return ExpressionHandler.evaluate(left, env) - ExpressionHandler.evaluate(right, env)
        elif op == "*":
            return ExpressionHandler.evaluate(left, env) * ExpressionHandler.evaluate(right, env)
        elif op == "/":
            l_val = ExpressionHandler.evaluate(left, env)
            r_val = ExpressionHandler.evaluate(right, env)
            return int(l_val / r_val)
        elif op == "%":
            l_val = ExpressionHandler.evaluate(left, env)
            r_val = ExpressionHandler.evaluate(right, env)
            return int(math.fmod(l_val, r_val))

        elif op == "<":
            return 1 if ExpressionHandler.evaluate(left, env) < ExpressionHandler.evaluate(right, env) else 0
        elif op == ">":
            return 1 if ExpressionHandler.evaluate(left, env) > ExpressionHandler.evaluate(right, env) else 0
        elif op == "<=":
            return 1 if ExpressionHandler.evaluate(left, env) <= ExpressionHandler.evaluate(right, env) else 0
        elif op == ">=":
            return 1 if ExpressionHandler.evaluate(left, env) >= ExpressionHandler.evaluate(right, env) else 0

        elif op == "==":
            return 1 if ExpressionHandler.evaluate(left, env) == ExpressionHandler.evaluate(right, env) else 0
        elif op == "!=":
            return 1 if ExpressionHandler.evaluate(left, env) != ExpressionHandler.evaluate(right, env) else 0

        elif op == "&&":
            return 1 if (ExpressionHandler.evaluate(left, env) != 0 and ExpressionHandler.evaluate(right, env) != 0) else 0
        elif op == "||":
            return 1 if (ExpressionHandler.evaluate(left, env) != 0 or ExpressionHandler.evaluate(right, env) != 0) else 0

        else:
            nclog(UnknownBinaryOperatorError(op))
            return 0

    @staticmethod
    def evaluate_call(call: Call, env: Environment) -> int:
        from .statement_handler import StatementHandler
        from .return_signal import ReturnSignal

        function_decl = env.get_function(call.functionName)
        if function_decl is None:
            nclog(UnknownFunctionError(call.functionName))
            return 0

        function_env = Environment(env)
        for index, parameter in enumerate(function_decl.parameters):
            function_env.set_variable(parameter, ExpressionHandler.evaluate(call.arguments[index], env))

        try:
            for statement in function_decl.body:
                StatementHandler.execute(statement, function_env)
            return 0
        except ReturnSignal as signal:
            return signal.value
