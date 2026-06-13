import unittest
import sys
import io
from src.main.python.main import main

class EndToEndTest(unittest.TestCase):
    def run_program(self, source: str) -> str:
        original_in = sys.stdin
        original_out = sys.stdout

        sys.stdin = io.StringIO(source)
        sys.stdout = io.StringIO()

        try:
            main()
            return sys.stdout.getvalue().strip()
        finally:
            sys.stdin = original_in
            sys.stdout = original_out

    def test_executes_arithmetic_assignments_end_to_end(self):
        source = """x = 1 + 2 * 3
y = x - 4
z = y / 3
r = y % 3"""
        output = self.run_program(source)
        self.assertEqual(output, "x: 7\ny: 3\nz: 1\nr: 0")

    def test_executes_if_true_branch_end_to_end(self):
        source = """x = 10
if x > 5 then y = 1 else y = 2"""
        output = self.run_program(source)
        self.assertEqual(output, "x: 10\ny: 1")

    def test_executes_if_false_branch_end_to_end(self):
        source = """x = 3
if x > 5 then y = 1 else y = 2"""
        output = self.run_program(source)
        self.assertEqual(output, "x: 3\ny: 2")

    def test_executes_while_loop_end_to_end(self):
        source = """x = 3
total = 0
while x > 0 do {
    total = total + x
    x = x - 1
}"""
        output = self.run_program(source)
        self.assertEqual(output, "x: 0\ntotal: 6")

    def test_executes_function_call_with_return_value_end_to_end(self):
        source = """fun add(a, b) {
    return a + b
}
result = add(20, 22)"""
        output = self.run_program(source)
        self.assertEqual(output, "result: 42")

    def test_executes_recursive_function_end_to_end(self):
        source = """fun fact(n) {
    if n <= 1 then return 1 else return n * fact(n - 1)
}
result = fact(5)"""
        output = self.run_program(source)
        self.assertEqual(output, "result: 120")

    def test_executes_boolean_and_comparison_expressions_end_to_end(self):
        source = """a = true && !false
b = 10 == 10
c = 10 != 20
d = 5 >= 5
e = false || true"""
        output = self.run_program(source)
        self.assertEqual(output, "a: 1\nb: 1\nc: 1\nd: 1\ne: 1")

    def test_ignores_line_and_block_comments_end_to_end(self):
        source = """// this is ignored
x = 1

/* this is also ignored */
y = x + 2"""
        output = self.run_program(source)
        self.assertEqual(output, "x: 1\ny: 3")

    def test_function_local_variables_are_not_printed_as_globals(self):
        source = """fun makeValue() {
    local = 99
    return local
}

result = makeValue()"""
        output = self.run_program(source)
        self.assertEqual(output, "result: 99")
        self.assertTrue("local:" not in output)

if __name__ == '__main__':
    unittest.main()
