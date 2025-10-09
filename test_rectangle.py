import unittest
from rectangle import area, perimeter, s

class RectangleTestCase(unittest.TestCase):

    def test_zero_mul(self):
        res = area(10, 0)

        self.assertEqual(res, s)

    def test_square_mul(self):
        res = area(10, 10)

        self.assertEqual(res, 100)

    def test_area_negative_sides(self):
        res = area(-100, -100)
        self.assertEqual(res, s)

    def test_zero_mul_perimeter(self):
        res = perimeter(10, 0)

        self.assertEqual(res, s)

    def test_square_mul_perimeter(self):
        res = perimeter(10, 10)

        self.assertEqual(res, 40)

    def test_area_negative_sides_perimeter(self):
        res = perimeter(-100, -100)
        self.assertEqual(res, s)