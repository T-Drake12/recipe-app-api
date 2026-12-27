"""
Sample Test.
"""

from django.test import SimpleTestCase

from app import calc


class CalcTests(SimpleTestCase):
    "Test the calc module"

    def test_add_numbers(self):
        "Test adding numbers together."
        res = calc.add(7, 2)
        self.assertEqual(res, 9)
        
        
    def test_multibecate_numbers(self):
        "Test multibecating numbers together."
        res = calc.multibecate(2, 5)
        self.assertEqual(res, 10)
        
        
    def test_division_numbers(self):
        """ Test Division numbers on each other """
        res = calc.division(8, 2)
        self.assertEqual(res, 4)
        
        
    def test_minus_numbers(self):
        """ Test Minus Numbers from each other """
        res = calc.minus(10, 3)
        self.assertEqual(res, 7)
        