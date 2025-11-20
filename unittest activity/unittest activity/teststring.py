import unittest
from stringtest import StringTest

class TestString(unittest.TestCase):
    def setUp(self):
        self.strtest = StringTest()

    def test_reverse_regular_string(self):
        self.assertEqual(self.strtest.reverse("hello"), "olleh")
        self.assertEqual(self.strtest.reverse("world"), "dlrow")
        self.assertEqual(self.strtest.reverse("hello world"), "dlrow olleh")
        
    def test_reverse_empty_string(self):
        self.assertEqual(self.strtest.reverse("python"), "")

    def test_palindrome(self):
        self.assertEqual(self.strtest.reverse("madam"), "madam")
        self.assertEqual(self.strtest.reverse("racecar"), "racecar")

if __name__ == '__main__':
    unittest.main()
