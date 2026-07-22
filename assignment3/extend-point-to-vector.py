#==============================================
# TASK 5: EXTENDING A CLASS
#==============================================
import math

class Point:
    """ A 2-D class. """

    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __eq__(self, other):
        if isinstance(other, Point):
            return (self.x, self.y) == (other.x, other.y)
        return NotImplemented

    def __str__(self) -> str:
        return f"Point({self.x}, {self.y})"

    def euclidean_dist(self, other: "Point") -> float:
        return math.hypot(self.x - other.x, self.y - other.y)


class Vector(Point):
    """ A 2-D vector, subclass of Point"""

    def __str__(self) -> str:
        return f"Vector<{self.x}, {self.y}>"

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)



## TEST ## 
p1 = Point(3, 4)
p2 = Point(-1, 0)

print(p1)
print(p1 == p2)
print(p1.euclidean_dist(p2))

v1 = Vector(3, 4)
v2 = Vector(-1, 0)
print(v1)
print(v1 + v2)

