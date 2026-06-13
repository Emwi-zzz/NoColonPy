from typing import Dict, List, Optional
from ..ast.ast_nodes import FunctionDecl
from ..log.error import IllegalFunctionOverriding
from ..log.nclog import nclog

class Variable:
    def __init__(self, name: str, value: int):
        self.name = name
        self.value = value

class Environment:
    def __init__(self, parent: Optional['Environment'] = None):
        self.parent = parent
        self.values: Dict[str, int] = {}
        self.functions: Dict[str, FunctionDecl] = {}

    def get_all_variables(self) -> List[Variable]:
        return [Variable(name, value) for name, value in self.values.items()]

    def get_variable(self, name: str) -> Optional[int]:
        current = self
        while current is not None:
            if name in current.values:
                return current.values[name]
            current = current.parent
        return None

    def set_variable(self, name: str, value: int) -> None:
        current = self
        while current is not None:
            if name in current.values:
                current.values[name] = value
                return
            current = current.parent
        self.values[name] = value

    def declare_function(self, function: FunctionDecl) -> None:
        if self.get_function(function.name) is not None:
            nclog(IllegalFunctionOverriding(function.name))
        self.functions[function.name] = function

    def get_function(self, name: str) -> Optional[FunctionDecl]:
        current = self
        while current is not None:
            if name in current.functions:
                return current.functions[name]
            current = current.parent
        return None
