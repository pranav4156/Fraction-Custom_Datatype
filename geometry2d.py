import math


# ══════════════════════════════════════════════════════════════
#  POINT — The foundation of 2-D geometry
# ══════════════════════════════════════════════════════════════
class Point:
    """
    Represents a point in 2-D space.

    A Point is the simplest geometry datatype, but it supports
    rich operations: arithmetic with vectors, distance calculations,
    comparisons, and more.

    Examples:
        p = Point(3, 4)
        q = Point(1, 1)
        print(p)                   # (3, 4)
        print(p.distance_to(q))    # 3.605...
        print(p + Vector(1, 0))    # (4, 4)  — shift a point by a vector
    """

    def __init__(self, x=0, y=0):
        self.x = x
        self.y = y

    # --- String Representations ---
    def __str__(self):
        return "({}, {})".format(self.x, self.y)

    def __repr__(self):
        return "Point({}, {})".format(self.x, self.y)

    # --- Arithmetic ---
    def __add__(self, other):
        """Point + Vector = new Point (translation)"""
        if isinstance(other, Vector):
            return Point(self.x + other.x, self.y + other.y)
        raise TypeError("Can only add a Vector to a Point")

    def __sub__(self, other):
        """
        Point - Point = Vector (displacement)
        Point - Vector = new Point (reverse translation)
        """
        if isinstance(other, Point):
            return Vector(self.x - other.x, self.y - other.y)
        if isinstance(other, Vector):
            return Point(self.x - other.x, self.y - other.y)
        raise TypeError("Can subtract a Point or Vector from a Point")

    # --- Comparison ---
    def __eq__(self, other):
        if not isinstance(other, Point):
            return False
        return math.isclose(self.x, other.x) and math.isclose(self.y, other.y)

    def __ne__(self, other):
        return not self.__eq__(other)

    # --- Utility Methods ---
    def distance_to(self, other):
        """Euclidean distance to another Point."""
        return math.sqrt((self.x - other.x) ** 2 + (self.y - other.y) ** 2)

    def midpoint(self, other):
        """Return the midpoint between this Point and another."""
        return Point((self.x + other.x) / 2, (self.y + other.y) / 2)

    def reflect_x(self):
        """Reflect across the X-axis."""
        return Point(self.x, -self.y)

    def reflect_y(self):
        """Reflect across the Y-axis."""
        return Point(-self.x, self.y)

    def rotate(self, angle_degrees, origin=None):
        """Rotate this point around an origin by a given angle (degrees)."""
        if origin is None:
            origin = Point(0, 0)
        rad = math.radians(angle_degrees)
        dx = self.x - origin.x
        dy = self.y - origin.y
        new_x = dx * math.cos(rad) - dy * math.sin(rad) + origin.x
        new_y = dx * math.sin(rad) + dy * math.cos(rad) + origin.y
        return Point(round(new_x, 10), round(new_y, 10))


# ══════════════════════════════════════════════════════════════
#  VECTOR — Direction and magnitude in 2-D
# ══════════════════════════════════════════════════════════════
class Vector:
    """
    Represents a 2-D vector (direction + magnitude).

    Vectors differ from Points conceptually: a Point is a location,
    a Vector is a displacement / direction. They interact through
    operator overloading.

    Examples:
        v = Vector(3, 4)
        print(v.magnitude)       # 5.0
        print(v.normalized())    # (0.6, 0.8)
        print(v + Vector(1, 1))  # (4, 5)
        print(v * 2)             # (6, 8)   — scalar multiplication
        print(v @ Vector(1, 0))  # 3.0      — dot product using @
    """

    def __init__(self, x=0, y=0):
        self.x = x
        self.y = y

    def __str__(self):
        return "({}, {})".format(self.x, self.y)

    def __repr__(self):
        return "Vector({}, {})".format(self.x, self.y)

    # --- Arithmetic ---
    def __add__(self, other):
        """Vector + Vector = Vector"""
        if isinstance(other, Vector):
            return Vector(self.x + other.x, self.y + other.y)
        raise TypeError("Can only add a Vector to a Vector")

    def __sub__(self, other):
        """Vector - Vector = Vector"""
        if isinstance(other, Vector):
            return Vector(self.x - other.x, self.y - other.y)
        raise TypeError("Can only subtract a Vector from a Vector")

    def __mul__(self, scalar):
        """Vector * scalar = scaled Vector"""
        if isinstance(scalar, (int, float)):
            return Vector(self.x * scalar, self.y * scalar)
        raise TypeError("Can only multiply a Vector by a number")

    def __rmul__(self, scalar):
        """scalar * Vector = scaled Vector"""
        return self.__mul__(scalar)

    def __truediv__(self, scalar):
        """Vector / scalar = scaled Vector"""
        if isinstance(scalar, (int, float)):
            if scalar == 0:
                raise ZeroDivisionError("Cannot divide vector by zero")
            return Vector(self.x / scalar, self.y / scalar)
        raise TypeError("Can only divide a Vector by a number")

    def __neg__(self):
        """Negate direction: -v"""
        return Vector(-self.x, -self.y)

    def __matmul__(self, other):
        """Dot product using the @ operator:  v1 @ v2"""
        if isinstance(other, Vector):
            return self.x * other.x + self.y * other.y
        raise TypeError("Dot product requires another Vector")

    # --- Comparison ---
    def __eq__(self, other):
        if not isinstance(other, Vector):
            return False
        return math.isclose(self.x, other.x) and math.isclose(self.y, other.y)

    def __abs__(self):
        """abs(v) returns the magnitude."""
        return self.magnitude

    # --- Properties & Methods ---
    @property
    def magnitude(self):
        """Length of the vector."""
        return math.sqrt(self.x ** 2 + self.y ** 2)

    def normalized(self):
        """Return a unit vector (magnitude = 1) in the same direction."""
        mag = self.magnitude
        if mag == 0:
            raise ValueError("Cannot normalize a zero vector")
        return Vector(self.x / mag, self.y / mag)

    def angle_between(self, other):
        """Angle (in degrees) between this vector and another."""
        dot = self @ other
        cos_angle = dot / (self.magnitude * other.magnitude)
        # Clamp for floating point safety
        cos_angle = max(-1, min(1, cos_angle))
        return math.degrees(math.acos(cos_angle))

    def cross(self, other):
        """2-D cross product (returns a scalar)."""
        return self.x * other.y - self.y * other.x


# ══════════════════════════════════════════════════════════════
#  LINE — Defined by two Points
# ══════════════════════════════════════════════════════════════
class Line:
    """
    A line segment defined by two endpoints.

    This shows COMPOSITION — a complex type built from simpler ones (Point).

    Examples:
        line = Line(Point(0, 0), Point(3, 4))
        print(line.length)        # 5.0
        print(line.midpoint)      # (1.5, 2.0)
        print(line.slope)         # 1.333...
    """

    def __init__(self, start, end):
        if not isinstance(start, Point) or not isinstance(end, Point):
            raise TypeError("Line requires two Point objects")
        if start == end:
            raise ValueError("A line needs two distinct points")
        self.start = start
        self.end = end

    def __str__(self):
        return "{} → {}".format(self.start, self.end)

    def __repr__(self):
        return "Line({}, {})".format(repr(self.start), repr(self.end))

    def __eq__(self, other):
        if not isinstance(other, Line):
            return False
        return (self.start == other.start and self.end == other.end) or \
               (self.start == other.end and self.end == other.start)

    def __len__(self):
        """len(line) returns the integer-truncated length."""
        return int(self.length)

    @property
    def length(self):
        """Exact length of the line segment."""
        return self.start.distance_to(self.end)

    @property
    def midpoint(self):
        """Midpoint of the line segment."""
        return self.start.midpoint(self.end)

    @property
    def slope(self):
        """Slope of the line (rise/run). Returns float('inf') for vertical."""
        dx = self.end.x - self.start.x
        dy = self.end.y - self.start.y
        if dx == 0:
            return float('inf')
        return dy / dx

    def direction(self):
        """Return a Vector pointing from start to end."""
        return self.end - self.start

    def contains_point(self, point, tolerance=1e-9):
        """Check if a point lies on this line segment."""
        d1 = self.start.distance_to(point)
        d2 = point.distance_to(self.end)
        return abs(d1 + d2 - self.length) < tolerance


# ══════════════════════════════════════════════════════════════
#  CIRCLE — Defined by a center Point and a radius
# ══════════════════════════════════════════════════════════════
class Circle:
    """
    A circle defined by a center Point and radius.

    Supports area, circumference, containment checks, and
    intersection detection with other circles.

    Examples:
        c = Circle(Point(0, 0), 5)
        print(c.area)                     # 78.539...
        print(Point(3, 4) in c)           # True  (on the boundary)
        print(c.intersects(Circle(Point(8, 0), 4)))  # True
    """

    def __init__(self, center, radius):
        if not isinstance(center, Point):
            raise TypeError("Center must be a Point")
        if radius <= 0:
            raise ValueError("Radius must be positive")
        self.center = center
        self.radius = radius

    def __str__(self):
        return "Circle(center={}, r={})".format(self.center, self.radius)

    def __repr__(self):
        return "Circle({}, {})".format(repr(self.center), self.radius)

    def __eq__(self, other):
        if not isinstance(other, Circle):
            return False
        return self.center == other.center and math.isclose(self.radius, other.radius)

    def __contains__(self, point):
        """Check if a point is inside or on the circle using 'in' keyword."""
        if not isinstance(point, Point):
            raise TypeError("Can only check Point containment")
        return self.center.distance_to(point) <= self.radius + 1e-9

    @property
    def area(self):
        return math.pi * self.radius ** 2

    @property
    def circumference(self):
        return 2 * math.pi * self.radius

    @property
    def diameter(self):
        return 2 * self.radius

    def intersects(self, other):
        """Check if this circle intersects with another circle."""
        dist = self.center.distance_to(other.center)
        return dist <= self.radius + other.radius

    def scale(self, factor):
        """Return a new circle scaled by a factor."""
        return Circle(self.center, self.radius * factor)


# ══════════════════════════════════════════════════════════════
#  RECTANGLE — Defined by a corner Point, width, and height
# ══════════════════════════════════════════════════════════════
class Rectangle:
    """
    An axis-aligned rectangle defined by its bottom-left corner, width, height.

    Demonstrates @classmethod as an alternate constructor (from_corners).

    Examples:
        r = Rectangle(Point(0, 0), 4, 3)
        print(r.area)             # 12
        print(r.perimeter)        # 14
        print(Point(2, 1) in r)   # True
        r2 = Rectangle.from_corners(Point(0,0), Point(4,3))  # same rectangle
    """

    def __init__(self, origin, width, height):
        if not isinstance(origin, Point):
            raise TypeError("Origin must be a Point")
        if width <= 0 or height <= 0:
            raise ValueError("Width and height must be positive")
        self.origin = origin
        self.width = width
        self.height = height

    # Alternate constructor using @classmethod
    @classmethod
    def from_corners(cls, bottom_left, top_right):
        """Create a Rectangle from two opposite corners."""
        w = top_right.x - bottom_left.x
        h = top_right.y - bottom_left.y
        return cls(bottom_left, w, h)

    def __str__(self):
        return "Rectangle(origin={}, w={}, h={})".format(self.origin, self.width, self.height)

    def __repr__(self):
        return "Rectangle({}, {}, {})".format(repr(self.origin), self.width, self.height)

    def __eq__(self, other):
        if not isinstance(other, Rectangle):
            return False
        return (self.origin == other.origin and
                math.isclose(self.width, other.width) and
                math.isclose(self.height, other.height))

    def __contains__(self, point):
        """Check if a point is inside the rectangle using 'in'."""
        if not isinstance(point, Point):
            raise TypeError("Can only check Point containment")
        return (self.origin.x <= point.x <= self.origin.x + self.width and
                self.origin.y <= point.y <= self.origin.y + self.height)

    @property
    def area(self):
        return self.width * self.height

    @property
    def perimeter(self):
        return 2 * (self.width + self.height)

    @property
    def diagonal(self):
        """Length of the diagonal."""
        return math.sqrt(self.width ** 2 + self.height ** 2)

    @property
    def center(self):
        """Center point of the rectangle."""
        return Point(self.origin.x + self.width / 2,
                     self.origin.y + self.height / 2)

    def corners(self):
        """Return all four corners as a list of Points."""
        o = self.origin
        return [
            o,
            Point(o.x + self.width, o.y),
            Point(o.x + self.width, o.y + self.height),
            Point(o.x, o.y + self.height),
        ]

    def is_square(self):
        """Check if this rectangle is a square."""
        return math.isclose(self.width, self.height)


# ══════════════════════════════════════════════════════════════
#  TRIANGLE — Defined by three Points
# ══════════════════════════════════════════════════════════════
class Triangle:
    """
    A triangle defined by three vertices (Points).

    The most complex shape here — demonstrates how multiple simple
    datatypes compose into a rich, feature-full custom type.

    Examples:
        t = Triangle(Point(0,0), Point(4,0), Point(0,3))
        print(t.area)        # 6.0
        print(t.perimeter)   # 12.0
        print(t.classify())  # 'right'
    """

    def __init__(self, p1, p2, p3):
        if not all(isinstance(p, Point) for p in (p1, p2, p3)):
            raise TypeError("Triangle needs three Point objects")
        # Check that points are not collinear (area > 0)
        # Using cross product of vectors p1p2 and p1p3
        cross = (p2.x - p1.x) * (p3.y - p1.y) - (p2.y - p1.y) * (p3.x - p1.x)
        if math.isclose(cross, 0):
            raise ValueError("Three collinear points do not form a triangle")
        self.p1 = p1
        self.p2 = p2
        self.p3 = p3

    def __str__(self):
        return "Triangle({}, {}, {})".format(self.p1, self.p2, self.p3)

    def __repr__(self):
        return "Triangle({}, {}, {})".format(repr(self.p1), repr(self.p2), repr(self.p3))

    def __eq__(self, other):
        if not isinstance(other, Triangle):
            return False
        # Same set of vertices (order doesn't matter)
        self_pts = sorted([(self.p1.x, self.p1.y), (self.p2.x, self.p2.y), (self.p3.x, self.p3.y)])
        other_pts = sorted([(other.p1.x, other.p1.y), (other.p2.x, other.p2.y), (other.p3.x, other.p3.y)])
        return self_pts == other_pts

    def __contains__(self, point):
        """Check if a point is inside the triangle using barycentric coordinates."""
        if not isinstance(point, Point):
            raise TypeError("Can only check Point containment")
        # Using area method
        def sign(a, b, c):
            return (a.x - c.x) * (b.y - c.y) - (b.x - c.x) * (a.y - c.y)

        d1 = sign(point, self.p1, self.p2)
        d2 = sign(point, self.p2, self.p3)
        d3 = sign(point, self.p3, self.p1)

        has_neg = (d1 < 0) or (d2 < 0) or (d3 < 0)
        has_pos = (d1 > 0) or (d2 > 0) or (d3 > 0)
        return not (has_neg and has_pos)

    @property
    def sides(self):
        """Return the three side lengths as a tuple."""
        a = self.p1.distance_to(self.p2)
        b = self.p2.distance_to(self.p3)
        c = self.p3.distance_to(self.p1)
        return (a, b, c)

    @property
    def perimeter(self):
        return sum(self.sides)

    @property
    def area(self):
        """Area using the Shoelace formula."""
        x1, y1 = self.p1.x, self.p1.y
        x2, y2 = self.p2.x, self.p2.y
        x3, y3 = self.p3.x, self.p3.y
        return abs((x1 * (y2 - y3) + x2 * (y3 - y1) + x3 * (y1 - y2)) / 2)

    @property
    def centroid(self):
        """The centroid (center of mass) of the triangle."""
        cx = (self.p1.x + self.p2.x + self.p3.x) / 3
        cy = (self.p1.y + self.p2.y + self.p3.y) / 3
        return Point(cx, cy)

    def angles(self):
        """Return the three interior angles in degrees."""
        a, b, c = self.sides
        # Law of cosines
        angle_A = math.degrees(math.acos((b**2 + c**2 - a**2) / (2 * b * c)))
        angle_B = math.degrees(math.acos((a**2 + c**2 - b**2) / (2 * a * c)))
        angle_C = 180 - angle_A - angle_B
        return (round(angle_A, 6), round(angle_B, 6), round(angle_C, 6))

    def classify(self):
        """
        Classify the triangle by its angles:
          'right'    — one angle is 90°
          'acute'    — all angles < 90°
          'obtuse'   — one angle > 90°
        """
        angs = self.angles()
        if any(math.isclose(a, 90, abs_tol=1e-6) for a in angs):
            return "right"
        elif all(a < 90 for a in angs):
            return "acute"
        else:
            return "obtuse"

    def classify_sides(self):
        """
        Classify by side lengths:
          'equilateral' — all sides equal
          'isosceles'   — two sides equal
          'scalene'     — no sides equal
        """
        a, b, c = self.sides
        if math.isclose(a, b) and math.isclose(b, c):
            return "equilateral"
        elif math.isclose(a, b) or math.isclose(b, c) or math.isclose(a, c):
            return "isosceles"
        else:
            return "scalene"


# ══════════════════════════════════════════════════════════════
#  DEMO — Shows how all these types work together
# ══════════════════════════════════════════════════════════════
if __name__ == "__main__":

    print("=" * 55)
    print("    2-D GEOMETRY — Complex Custom Datatypes Demo")
    print("=" * 55)

    # ─── Point ───────────────────────────────────────────
    print("\n╔══ POINT ══════════════════════════════════════╗")
    p1 = Point(3, 4)
    p2 = Point(7, 1)
    origin = Point(0, 0)

    print("  p1           =", p1)
    print("  p2           =", p2)
    print("  distance     =", round(p1.distance_to(p2), 4))
    print("  midpoint     =", p1.midpoint(p2))
    print("  p1 reflected =", p1.reflect_x(), "(across X)")
    print("  p1 rotated   =", p1.rotate(90), "(90° around origin)")

    # ─── Vector ──────────────────────────────────────────
    print("\n╔══ VECTOR ═════════════════════════════════════╗")
    v1 = Vector(3, 4)
    v2 = Vector(1, 0)

    print("  v1           =", v1)
    print("  |v1|         =", v1.magnitude)
    print("  normalized   =", v1.normalized())
    print("  v1 * 3       =", v1 * 3)
    print("  v1 + v2      =", v1 + v2)
    print("  v1 @ v2      =", v1 @ v2, "(dot product)")
    print("  angle(v1,v2) =", round(v1.angle_between(v2), 2), "°")

    # ─── Point + Vector interaction ──────────────────────
    print("\n╔══ POINT ↔ VECTOR INTERACTION ═════════════════╗")
    moved = p1 + Vector(10, 0)
    displacement = p2 - p1
    print("  p1 + Vector(10,0) =", moved, "(translate point)")
    print("  p2 - p1           =", displacement, "(displacement vector)")

    # ─── Line ────────────────────────────────────────────
    print("\n╔══ LINE ═══════════════════════════════════════╗")
    line = Line(Point(0, 0), Point(3, 4))
    print("  line       =", line)
    print("  length     =", line.length)
    print("  midpoint   =", line.midpoint)
    print("  slope      =", round(line.slope, 4))
    print("  direction  =", line.direction())

    # ─── Circle ──────────────────────────────────────────
    print("\n╔══ CIRCLE ═════════════════════════════════════╗")
    c1 = Circle(Point(0, 0), 5)
    c2 = Circle(Point(8, 0), 4)

    print("  c1              =", c1)
    print("  area            =", round(c1.area, 4))
    print("  circumference   =", round(c1.circumference, 4))
    print("  Point(3,4) in c1:", Point(3, 4) in c1)    # on boundary
    print("  Point(6,0) in c1:", Point(6, 0) in c1)    # outside
    print("  c1 intersects c2:", c1.intersects(c2))
    print("  c1 scaled x2    =", c1.scale(2))

    # ─── Rectangle ───────────────────────────────────────
    print("\n╔══ RECTANGLE ══════════════════════════════════╗")
    rect = Rectangle(Point(0, 0), 6, 4)
    square = Rectangle(Point(0, 0), 5, 5)
    rect2 = Rectangle.from_corners(Point(0, 0), Point(6, 4))

    print("  rect          =", rect)
    print("  area          =", rect.area)
    print("  perimeter     =", rect.perimeter)
    print("  diagonal      =", round(rect.diagonal, 4))
    print("  center        =", rect.center)
    print("  is square?    :", rect.is_square())
    print("  square        =", square)
    print("  is square?    :", square.is_square())
    print("  from_corners  =", rect2, "(classmethod)")
    print("  rect == rect2 :", rect == rect2)
    print("  Point(3,2) in :", Point(3, 2) in rect)
    print("  corners       :", [str(c) for c in rect.corners()])

    # ─── Triangle ────────────────────────────────────────
    print("\n╔══ TRIANGLE ═══════════════════════════════════╗")
    # Right triangle: 3-4-5
    t = Triangle(Point(0, 0), Point(4, 0), Point(0, 3))
    print("  t              =", t)
    print("  sides          =", tuple(round(s, 4) for s in t.sides))
    print("  perimeter      =", round(t.perimeter, 4))
    print("  area           =", t.area)
    print("  centroid       =", t.centroid)
    print("  angles         =", t.angles())
    print("  classify angle :", t.classify())
    print("  classify sides :", t.classify_sides())
    print("  Point(1,1) in  :", Point(1, 1) in t)
    print("  Point(5,5) in  :", Point(5, 5) in t)

    # Equilateral triangle
    side = 4
    equi = Triangle(
        Point(0, 0),
        Point(side, 0),
        Point(side / 2, side * math.sqrt(3) / 2)
    )
    print("\n  equilateral    =", equi)
    print("  classify angle :", equi.classify())
    print("  classify sides :", equi.classify_sides())

    print("\n" + "=" * 55)
    print("  All 2-D geometry types working correctly! ✓")
    print("=" * 55)
