import unittest
from calculator import Calculator

class TestCalculator(unittest.TestCase):
    
    def setUp(self):
        self.calc = Calculator()
    
    def test_add_positive_numbers(self):
        self.assertEqual(self.calc.addition(5, 2), 8)
        self.assertEqual(self.calc.addition(10, 20), 30)
        self.assertEqual(self.calc.addition(100, 250), 350)

    def test_add_negative_numbers(self):
        self.assertEqual(self.calc.addition(-5, -3), -8)
        self.assertEqual(self.calc.addition(-10, -20), -30)
        self.assertEqual(self.calc.addition(-7, -13), -20)
    
    def test_add_mixed_numbers(self):
        self.assertEqual(self.calc.addition(5, -3), 2)
        self.assertEqual(self.calc.addition(-10, 20), 10)
        self.assertEqual(self.calc.addition(15, -15), 0)
        
if __name__ == '__main__':
    unittest.main()
