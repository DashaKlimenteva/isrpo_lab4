import unittest

s = "Incorrect values are entered"
def area(a, b):
    """
        Calculates the area of a rectangle.

        Parameters:
        a (float): Length of the rectangle
        b (float): Width of the rectangle

        Returns:
        float: Area of the rectangle

        Example:
        >>> area(4, 5)
        20
        """

    if a > 0 and b > 0:
        return a * b
    else:
        return s


def perimeter(a, b):
    """
        Calculates the perimeter of a rectangle.

        Parameters:
        a (float): Length of the rectangle
        b (float): Width of the rectangle

        Returns:
        float: Perimeter of the rectangle

        Example:
        >>> perimeter(4, 5)
        18
        """

    if a > 0 and b > 0:
        return 2*(a + b)
    else:
        return s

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