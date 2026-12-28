import unittest


class TestCalculator(unittest.TestCase):

    def test_addition(self):
        self.assertEqual(5 + 3, 8)

    def test_subtraction(self):
        self.assertEqual(10 - 4, 6)

    def test_multiplication(self):
        self.assertEqual(6 * 7, 42)

    def test_division(self):
        self.assertEqual(20 / 5, 4)

    def test_zero_division(self):
        with self.assertRaises(ZeroDivisionError):
            10 / 0


if __name__ == "__main__":
    unittest.main()
