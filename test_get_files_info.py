import unittest
from functions.get_files_info import get_files_info


class TestCalculator(unittest.TestCase):
    def test_with_calculator(self):
        result = get_files_info("calculator", ".")
        expected = (
            """Result for current directory:
  - lorem.txt: file_size=20074 bytes, is_dir=False
  - tests.py: file_size=1331 bytes, is_dir=False
  - main.py: file_size=719 bytes, is_dir=False
  - pkg: file_size=160 bytes, is_dir=True"""
        )
        print(result)
        self.assertEqual(result, expected)

    def test_with_pkg(self):
        result = get_files_info("calculator", "pkg")
        expected = (
            """Result for 'pkg' directory:
  - render.py: file_size=376 bytes, is_dir=False
  - calculator.py: file_size=1721 bytes, is_dir=False"""
        )
        print(result)
        self.assertEqual(result, expected)

    def test_with_bin(self):
        result = get_files_info("calculator", "/bin")
        expected = (
            """Result for '/bin' directory:
    Error: Cannot list "/bin" as it is outside the permitted working directory"""
        )
        print(result)
        self.assertEqual(result, expected)

    def test_dot_dot(self):
        result = get_files_info("calculator", "../")
        expected = (
            """Result for '../' directory:
    Error: Cannot list "../" as it is outside the permitted working directory"""
        )
        print(result)
        self.assertEqual(result, expected)


if __name__ == "__main__":
    unittest.main()
