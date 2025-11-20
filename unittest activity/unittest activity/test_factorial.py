import unittest
from factorial import Factorial

class TestFactorial(unittest.TestCase):
    def setUp(self):
        self.fac = Factorial()
    
    def test_factorial_positive(self):
        self.assertEqual(self.fac.factorial(3), 6)
        self.assertEqual(self.fac.factorial(4), 24)
        self.assertEqual(self.fac.factorial(5), 120)

    def test_factorial_zero(self):
        self.assertEqual(self.fac.factorial(0), 1)

    def test_factorial_negative(self):
        with self.assertRaises(ValueError):
            self.fac.factorial(-5)
        with self.assertRaises(ValueError):
            self.fac.factorial(-1)

if __name__ == '__main__':
    unittest.main()
