import unittest
from primecheck import PrimeCheck

class TestPrime(unittest.TestCase):
    def setUp(self):
        self.checker = PrimeCheck()

    def test_prime_numbers(self):
        self.assertTrue(self.checker.isprime(2))
        self.assertTrue(self.checker.isprime(3))
        self.assertTrue(self.checker.isprime(5))
        self.assertTrue(self.checker.isprime(4))

    def test_non_prime_numbers(self):
        self.assertFalse(self.checker.isprime(4))
        self.assertFalse(self.checker.isprime(6))
        self.assertFalse(self.checker.isprime(9))
        self.assertFalse(self.checker.isprime(10))

    def test_edge_cases(self):
        self.assertFalse(self.checker.isprime(0))
        self.assertFalse(self.checker.isprime(1))
        self.assertFalse(self.checker.isprime(-5))

if __name__ == '__main__': 
    unittest.main()
