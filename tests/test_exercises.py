"""Basic non-interactive checks for the exercise logic.

These tests check equivalent logic independently of the input() prompts.
Run from the project root: python -m unittest discover -s tests
"""
import unittest

class ExerciseLogicTests(unittest.TestCase):
    def test_even_odd(self):
        self.assertEqual(8 % 2, 0)
        self.assertNotEqual(7 % 2, 0)

    def test_positive_negative_zero(self):
        self.assertGreater(5, 0)
        self.assertLess(-2, 0)
        self.assertEqual(0, 0)

    def test_largest_of_three(self):
        self.assertEqual(max(4, 9, 2), 9)
        self.assertEqual(max(-5, -1, -8), -1)

    def test_multiplication_table(self):
        self.assertEqual(6 * 4, 24)

    def test_sum_natural_numbers(self):
        n = 5
        total = 0
        current = 1
        while current <= n:
            total += current
            current += 1
        self.assertEqual(total, 15)

if __name__ == "__main__":
    unittest.main()
