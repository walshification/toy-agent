import unittest

from config import FILE_READ_LIMIT
from functions.get_file_content import get_file_content


class TestCalculator(unittest.TestCase):
    def test_truncates(self):
        result = get_file_content("calculator", "lorem.txt")
        self.assertAlmostEqual(len(result), FILE_READ_LIMIT, delta=51)

    def test_content(self):
        print(get_file_content("calculator", "main.py"))
        print(get_file_content("calculator", "pkg/calculator.py"))
        print(get_file_content("calculator", "/bin/cat"))
        print(get_file_content("calculator", "pkg/does_not_exist.py"))


if __name__ == "__main__":
    unittest.main()
