import unittest

from functions.write_file import write_file


class TestCalculator(unittest.TestCase):
    def test_content(self):
        print(write_file("calculator", "testlorem.txt", "wait, this isn't lorem ipsum"))
        print(
            write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
        )
        print(write_file("calculator", "/tmp/temp.txt", "this should not be allowed"))


if __name__ == "__main__":
    unittest.main()
