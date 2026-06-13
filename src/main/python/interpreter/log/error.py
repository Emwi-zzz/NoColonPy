from typing import Optional

class Error:
    @property
    def message(self) -> str:
        raise NotImplementedError()

class UnknownStatementError(Error):
    def __init__(self, name: Optional[str] = None):
        self.name = name
    
    @property
    def message(self) -> str:
        return f"Unknown statement: {self.name}"

class UnknownExpressionError(Error):
    def __init__(self, name: Optional[str] = None):
        self.name = name
    
    @property
    def message(self) -> str:
        return f"Unknown expression: {self.name}"

class UnknownPrimaryExpressionError(Error):
    def __init__(self, name: Optional[str] = None):
        self.name = name
    
    @property
    def message(self) -> str:
        return f"Unknown primary expression: {self.name}"

class UnknownFunctionError(Error):
    def __init__(self, name: Optional[str] = None):
        self.name = name
    
    @property
    def message(self) -> str:
        return f"Unknown function: {self.name}"

class UnknownVariableError(Error):
    def __init__(self, name: Optional[str] = None):
        self.name = name
    
    @property
    def message(self) -> str:
        return f"Unknown variable: {self.name}"

class IllegalFunctionOverriding(Error):
    def __init__(self, name: Optional[str] = None):
        self.name = name
    
    @property
    def message(self) -> str:
        return f"Illegal function overriding: {self.name}"

class UnknownUnaryOperatorError(Error):
    def __init__(self, name: Optional[str] = None):
        self.name = name
    
    @property
    def message(self) -> str:
        return f"Unknown unary operator: {self.name}"

class UnknownBinaryOperatorError(Error):
    def __init__(self, name: Optional[str] = None):
        self.name = name
    
    @property
    def message(self) -> str:
        return f"Unknown binary operator: {self.name}"
