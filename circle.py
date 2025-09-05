import math
import unittest

s = "Incorrect values are entered"
def area(r):
    """
      Calculates the area of a circle.

      Parameters:
      r (float): Radius of the circle

      Returns:
      float: Area of the circle

        Example:
        >>> area(5)
        78.53981633974483
      """
    if r > 0:
        return math.pi * r * r
    else: return s


def perimeter(r):
    """
       Calculates the perimeter (circumference) of a circle.

       Parameters:
       r (float): Radius of the circle

       Returns:
       float: Perimeter of the circle

       Example:
        >>> perimeter(5)
        31.415926535897932
    """
    if r > 0: return 2 * math.pi * r
    else: return s

class CircleTestCase(unittest.TestCase):
    def test_zero_mul(self):
        res = area(5)

        self.assertEqual(res, 78.53981633974483)

    def test_square_mul(self):
        res = area(0)

        self.assertEqual(res, s)

    def test_area_negative_sides(self):
        res = area(-100)
        self.assertEqual(res, s)

    def test_zero_mul_perimeter(self):
        res = perimeter(5)

        self.assertEqual(res, 31.415926535897932)

    def test_square_mul_perimeter(self):
        res = perimeter(0)

        self.assertEqual(res, s)

    def test_area_negative_sides_perimeter(self):
        res = perimeter(-100)
        self.assertEqual(res, s)


