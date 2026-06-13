import sys
from antlr4 import InputStream, CommonTokenStream
from interpreter.parser.NoColonLexer import NoColonLexer
from interpreter.parser.NoColonParser import NoColonParser
from interpreter.environment.environment import Environment
from interpreter.parser.program_mapper import to_ast_program
from interpreter.ast.evaluate.statement_handler import StatementHandler

def main():
    try:
        input_data = sys.stdin.read()
        
        char_stream = InputStream(input_data)
        lexer = NoColonLexer(char_stream)
        tokens = CommonTokenStream(lexer)
        parser = NoColonParser(tokens)
        
        program_context = parser.program()
        ast = to_ast_program(program_context)
        
        global_environment = Environment()
        
        for statement in ast:
            StatementHandler.execute(statement, global_environment)
            
        result = global_environment.get_all_variables()
        for variable in result:
            print(f"{variable.name}: {variable.value}")
            
    except Exception as e:
        print(str(e))

if __name__ == "__main__":
    main()
