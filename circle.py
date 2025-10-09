import math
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



