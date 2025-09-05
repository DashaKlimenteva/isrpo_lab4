import unittest

s = "Incorrect values are entered"

def area(a):
    """
       Calculates the area of a square.

       Parameters:
       a (float): Side length of the square

       Returns:
       float: Area of the square

       Example:
        >>> area(4)
        16
    """
    if a > 0:
        return a * a
    else:
        return s


def perimeter(a):
    """
       Calculates the perimeter of a square.

       Parameters:
       a (float): Side length of the square

       Returns:
       float: Perimeter of the square

        Example:
        >>> perimeter(4)
        16
       """
    if a > 0:
        return 4 * a
    else:
        return s

class SquareTestCase(unittest.TestCase):
    def test_zero_mul(self):
        res = area(10)

        self.assertEqual(res, 100)

    def test_square_mul(self):
        res = area(0)

        self.assertEqual(res, s)

    def test_area_negative_sides(self):
        res = area(-100)
        self.assertEqual(res, s)

    def test_zero_mul_perimeter(self):
        res = perimeter(10)

        self.assertEqual(res, 40)

    def test_square_mul_perimeter(self):
        res = perimeter(0)

        self.assertEqual(res, s)

    def test_area_negative_sides_perimeter(self):
        res = perimeter(-100)
        self.assertEqual(res, s)
