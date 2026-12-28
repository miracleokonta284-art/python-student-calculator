import unittest

from src.calculator import add, subtract, multiply, divide


class TestCalculator(unittest.TestCase):

    def test_addition(self):
        self.assertEqual(add(5, 3), 8)

    def test_subtraction(self):
        self.assertEqual(subtract(10, 4), 6)

    def test_multiplication(self):
        self.assertEqual(multiply(6, 7), 42)

    def test_division(self):
        self.assertEqual(divide(20, 5), 4)

    def test_zero_division(self):
        with self.assertRaises(ValueError):
            divide(10, 0)


if __name__ == "__main__":
    unittest.main()
    def test_addition_with_negative_numbers(self):
        self.assertEqual(add(-5, 3), -2)

    def test_decimal_multiplication(self):
        self.assertEqual(multiply(2.5, 4), 10.0)

    def test_subtracting_negative_numbers(self):
        self.assertEqual(subtract(5, -3), 8)

    def test_division_with_negative_numbers(self):
        self.assertEqual(divide(-10, 2), -5)
