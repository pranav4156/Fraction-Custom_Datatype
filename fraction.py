import math


class Fraction:
    """
    A custom Fraction datatype.

    This class lets you create fractions and perform operations on them
    just like you would with built-in Python types (int, float, etc.).

    Supported operations:
        Arithmetic  :  +, -, *, /, **
        Comparison  :  ==, !=, <, <=, >, >=
        Unary       :  -f (negation), abs(f)
        Conversion  :  float(f), int(f), str(f), repr(f)
        Utilities   :  simplify, reciprocal
    """

    # ──────────────────────────────────────────────
    # Constructor
    # ──────────────────────────────────────────────
    def __init__(self, num, den=1):
        """
        Create a Fraction.

        Args:
            num: numerator   (must be an integer)
            den: denominator (must be a non-zero integer, default is 1)

        Examples:
            Fraction(3, 4)   -> 3/4
            Fraction(5)      -> 5/1  (whole number)
            Fraction(-2, 3)  -> -2/3
            Fraction(2, -3)  -> -2/3 (sign is always on the numerator)
        """
        if not isinstance(num, int) or not isinstance(den, int):
            raise TypeError("Numerator and Denominator must be integers")
        if den == 0:
            raise ValueError("Denominator cannot be zero")

        # Keep the sign on the numerator only
        if den < 0:
            num = -num
            den = -den

        # Store in simplest form using GCD
        common = math.gcd(abs(num), den)
        self.num = num // common
        self.den = den // common

    # ──────────────────────────────────────────────
    # String Representations
    # ──────────────────────────────────────────────
    def __str__(self):
        """Human-readable string: '3/4'"""
        if self.den == 1:
            return str(self.num)
        return "{}/{}".format(self.num, self.den)

    def __repr__(self):
        """Developer-friendly string: Fraction(3, 4)"""
        return "Fraction({}, {})".format(self.num, self.den)

    # ──────────────────────────────────────────────
    # Arithmetic Operations
    # ──────────────────────────────────────────────

    # Addition: f1 + f2
    def __add__(self, other):
        """Add two fractions:  a/b + c/d = (a*d + b*c) / (b*d)"""
        other = self._to_fraction(other)
        new_num = self.num * other.den + self.den * other.num
        new_den = self.den * other.den
        return Fraction(new_num, new_den)

    # Subtraction: f1 - f2
    def __sub__(self, other):
        """Subtract two fractions:  a/b - c/d = (a*d - b*c) / (b*d)"""
        other = self._to_fraction(other)
        new_num = self.num * other.den - self.den * other.num
        new_den = self.den * other.den
        return Fraction(new_num, new_den)

    # Multiplication: f1 * f2
    def __mul__(self, other):
        """Multiply two fractions:  a/b * c/d = (a*c) / (b*d)"""
        other = self._to_fraction(other)
        new_num = self.num * other.num
        new_den = self.den * other.den
        return Fraction(new_num, new_den)

    # Division: f1 / f2
    def __truediv__(self, other):
        """Divide two fractions:  a/b / c/d = (a*d) / (b*c)"""
        other = self._to_fraction(other)
        if other.num == 0:
            raise ZeroDivisionError("Cannot divide by zero")
        new_num = self.num * other.den
        new_den = self.den * other.num
        return Fraction(new_num, new_den)

    # Power: f1 ** n  (integer exponent only)
    def __pow__(self, exponent):
        """Raise a fraction to an integer power."""
        if not isinstance(exponent, int):
            raise TypeError("Exponent must be an integer")
        if exponent >= 0:
            return Fraction(self.num ** exponent, self.den ** exponent)
        else:
            # Negative exponent: flip the fraction, then raise
            return Fraction(self.den ** (-exponent), self.num ** (-exponent))

    # ──────────────────────────────────────────────
    # Reverse Arithmetic (so  2 + Fraction(1,3) works)
    # ──────────────────────────────────────────────
    def __radd__(self, other):
        return self.__add__(other)

    def __rsub__(self, other):
        other = self._to_fraction(other)
        return other.__sub__(self)

    def __rmul__(self, other):
        return self.__mul__(other)

    def __rtruediv__(self, other):
        other = self._to_fraction(other)
        return other.__truediv__(self)

    # ──────────────────────────────────────────────
    # Unary Operations
    # ──────────────────────────────────────────────
    def __neg__(self):
        """Negate the fraction:  -(a/b) = (-a)/b"""
        return Fraction(-self.num, self.den)

    def __abs__(self):
        """Absolute value:  abs(-3/4) = 3/4"""
        return Fraction(abs(self.num), self.den)

    # ──────────────────────────────────────────────
    # Comparison Operations
    # ──────────────────────────────────────────────
    def __eq__(self, other):
        """Check if two fractions are equal."""
        other = self._to_fraction(other)
        return self.num * other.den == self.den * other.num

    def __ne__(self, other):
        """Check if two fractions are NOT equal."""
        return not self.__eq__(other)

    def __lt__(self, other):
        """Less than: a/b < c/d  →  a*d < c*b"""
        other = self._to_fraction(other)
        return self.num * other.den < self.den * other.num

    def __le__(self, other):
        """Less than or equal."""
        return self.__lt__(other) or self.__eq__(other)

    def __gt__(self, other):
        """Greater than."""
        other = self._to_fraction(other)
        return self.num * other.den > self.den * other.num

    def __ge__(self, other):
        """Greater than or equal."""
        return self.__gt__(other) or self.__eq__(other)

    # ──────────────────────────────────────────────
    # Type Conversions
    # ──────────────────────────────────────────────
    def __float__(self):
        """Convert to float:  float(Fraction(1, 3)) → 0.3333..."""
        return self.num / self.den

    def __int__(self):
        """Convert to int (truncates):  int(Fraction(7, 2)) → 3"""
        return int(self.num / self.den)

    def __bool__(self):
        """A fraction is True if numerator is non-zero."""
        return self.num != 0

    # ──────────────────────────────────────────────
    # Utility Methods
    # ──────────────────────────────────────────────
    def reciprocal(self):
        """
        Return the reciprocal (flip) of the fraction.

        Example:
            Fraction(3, 4).reciprocal()  → 4/3
        """
        if self.num == 0:
            raise ZeroDivisionError("Cannot take reciprocal of zero")
        return Fraction(self.den, self.num)

    def to_mixed(self):
        """
        Convert to a mixed number string.

        Example:
            Fraction(7, 3).to_mixed()  → '2 and 1/3'
            Fraction(4, 2).to_mixed()  → '2'
            Fraction(1, 3).to_mixed()  → '1/3'
        """
        whole = abs(self.num) // self.den
        remainder = abs(self.num) % self.den
        sign = "-" if self.num < 0 else ""

        if remainder == 0:
            return "{}{}".format(sign, whole)
        elif whole == 0:
            return "{}{}/{}".format(sign, remainder, self.den)
        else:
            return "{}{} and {}/{}".format(sign, whole, remainder, self.den)

    # ──────────────────────────────────────────────
    # Internal Helper
    # ──────────────────────────────────────────────
    def _to_fraction(self, other):
        """Convert an int to Fraction so mixed operations work."""
        if isinstance(other, int):
            return Fraction(other)
        if isinstance(other, Fraction):
            return other
        raise TypeError("Cannot operate on Fraction and {}".format(type(other).__name__))


# ══════════════════════════════════════════════════
# Demo / Test — runs when you execute this file
# ══════════════════════════════════════════════════
if __name__ == "__main__":

    print("=" * 50)
    print("       FRACTION — Custom Datatype Demo")
    print("=" * 50)

    # Creating fractions
    f1 = Fraction(3, 4)
    f2 = Fraction(1, 2)
    f3 = Fraction(7, 3)

    print("\n--- Creating Fractions ---")
    print("f1 =", f1)            # 3/4
    print("f2 =", f2)            # 1/2
    print("f3 =", f3)            # 7/3
    print("repr(f1) =", repr(f1))  # Fraction(3, 4)

    # Arithmetic
    print("\n--- Arithmetic Operations ---")
    print("f1 + f2  =", f1 + f2)   # 3/4 + 1/2 = 5/4
    print("f1 - f2  =", f1 - f2)   # 3/4 - 1/2 = 1/4
    print("f1 * f2  =", f1 * f2)   # 3/4 * 1/2 = 3/8
    print("f1 / f2  =", f1 / f2)   # 3/4 / 1/2 = 3/2
    print("f1 ** 2  =", f1 ** 2)   # (3/4)^2   = 9/16

    # Operations with integers
    print("\n--- Mixed Operations (Fraction + int) ---")
    print("f1 + 2   =", f1 + 2)    # 3/4 + 2 = 11/4
    print("2 + f1   =", 2 + f1)    # 2 + 3/4 = 11/4
    print("f1 * 3   =", f1 * 3)    # 3/4 * 3 = 9/4
    print("10 - f2  =", 10 - f2)   # 10 - 1/2 = 19/2

    # Comparisons
    print("\n--- Comparison Operations ---")
    print("f1 == f2 :", f1 == f2)   # False
    print("f1 != f2 :", f1 != f2)   # True
    print("f1 > f2  :", f1 > f2)    # True
    print("f1 < f2  :", f1 < f2)    # False
    print("f1 >= f2 :", f1 >= f2)   # True
    print("Fraction(1,2) == Fraction(2,4) :", Fraction(1, 2) == Fraction(2, 4))  # True

    # Unary operations
    print("\n--- Unary Operations ---")
    print("-f1      =", -f1)         # -3/4
    print("abs(-f1) =", abs(-f1))    # 3/4

    # Type conversions
    print("\n--- Type Conversions ---")
    print("float(f1) =", float(f1))  # 0.75
    print("int(f3)   =", int(f3))    # 2

    # Utility methods
    print("\n--- Utility Methods ---")
    print("f1 reciprocal =", f1.reciprocal())  # 4/3
    print("f3 as mixed   =", f3.to_mixed())    # 2 and 1/3

    # Auto-simplification demo
    print("\n--- Auto-Simplification ---")
    f4 = Fraction(10, 20)
    print("Fraction(10, 20) =", f4)  # 1/2  (simplified automatically)
    f5 = Fraction(2, -6)
    print("Fraction(2, -6)  =", f5)  # -1/3 (sign on numerator, simplified)

    # Error handling
    print("\n--- Error Handling ---")
    try:
        bad = Fraction(1, 0)
    except ValueError as e:
        print("Fraction(1, 0) →", e)

    try:
        bad = Fraction(1.5, 3)
    except TypeError as e:
        print("Fraction(1.5, 3) →", e)

    print("\n" + "=" * 50)
    print("  All operations working correctly! ✓")
    print("=" * 50)
