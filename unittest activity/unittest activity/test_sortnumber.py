import unittest
from sortnumber import SortNum

class TestSortNum(unittest.TestCase):

    def setUp(self):
        self.sorter = SortNum()  

    def test_sort_unsorted_list(self):
        self.assertEqual(self.sorter.sort([5, 3, 8, 1, 2]), [1, 2, 3, 5, 8])
        self.assertEqual(self.sorter.sort([10, -1, 2, 0]), [-1, 0, 2, 10])


    def test_sort_already_sorted_list(self):
        self.assertEqual(self.sorter.sort([1, 2, 3, 4, 5]), [1, 2, 3, 4, 5])
        self.assertEqual(self.sorter.sort([-3, -2, -1, 0]), [-3, -2, -1, 0])

    def test_sort_empty_list(self):
        self.assertEqual(self.sorter.sort([]), [])

if __name__ == '__main__':
    unittest.main()
