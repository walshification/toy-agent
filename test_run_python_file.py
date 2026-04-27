import unittest

from functions.run_python_file import run_python_file


class TestCalculator(unittest.TestCase):
    def test_content(self):
        print(run_python_file("calculator", "main.py"))
        print(run_python_file("calculator", "main.py", ["3 + 5"]))
        print(run_python_file("calculator", "tests.py"))
        print(run_python_file("calculator", "../main.py"))
        print(run_python_file("calculator", "nonexistent.py"))
        print(run_python_file("calculator", "lorem.txt"))


if __name__ == "__main__":
    unittest.main()
