from dataclasses import dataclass
from typing import List, Optional, Any

class Node:
    pass

class Expression(Node):
    pass

@dataclass
class Literal(Expression):
    value: int

@dataclass
class Variable(Expression):
    name: str

@dataclass
class UnaryOp(Expression):
    op: str
    right: Expression

@dataclass
class BinaryOp(Expression):
    left: Expression
    op: str
    right: Expression

@dataclass
class Call(Expression):
    functionName: str
    arguments: List[Expression]

class Statement(Node):
    pass

@dataclass
class Assignment(Statement):
    name: str
    expression: Expression

@dataclass
class If(Statement):
    condition: Expression
    thenBranch: List[Statement]
    elseBranch: Optional[List[Statement]]

@dataclass
class While(Statement):
    condition: Expression
    body: List[Statement]

@dataclass
class FunctionDecl(Statement):
    name: str
    parameters: List[str]
    body: List[Statement]

@dataclass
class Return(Statement):
    expression: Expression

@dataclass
class Block(Statement):
    statements: List[Statement]
