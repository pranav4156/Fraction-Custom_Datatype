# 🔢 Fraction — Custom Datatype in Python

A fully-featured **custom `Fraction` datatype** built from scratch in Python, demonstrating the power of **OOP** and **magic (dunder) methods** to make your own types behave like built-in Python types.

---

## 📌 What This Project Is About

This project explores two important Python concepts:

1. **Object-Oriented Programming (OOP)** — Designing a class with attributes, methods, encapsulation, and clean interfaces.
2. **Magic / Dunder Methods** — Special methods like `__add__`, `__eq__`, `__str__`, etc., that let Python's built-in operators (`+`, `==`, `str()`) work seamlessly with your custom type.

---

## ✨ Features

| Category       | Operations Supported                        |
|----------------|---------------------------------------------|
| Arithmetic     | `+`, `-`, `*`, `/`, `**`                    |
| Comparison     | `==`, `!=`, `<`, `<=`, `>`, `>=`            |
| Unary          | `-f` (negation), `abs(f)`                   |
| Conversion     | `float(f)`, `int(f)`, `str(f)`, `repr(f)`  |
| Reverse Ops    | `2 + Fraction(1,3)` — integer-first ops     |
| Utilities      | `.reciprocal()`, `.to_mixed()`              |
| Auto-Simplify  | `Fraction(10, 20)` → `1/2` automatically    |

---

## 🚀 Getting Started

### Prerequisites
- Python 3.x (no external libraries needed — uses only built-in `math.gcd`)

### Run the Demo
```bash
python fraction.py
```

This will run the full demo at the bottom of the file, showing every feature in action.

---

## 📖 Usage Examples

```python
from fraction import Fraction

# Creating fractions
f1 = Fraction(3, 4)     # → 3/4
f2 = Fraction(1, 2)     # → 1/2
f3 = Fraction(7, 3)     # → 7/3  (auto-simplified)

# Arithmetic
print(f1 + f2)          # → 5/4
print(f1 - f2)          # → 1/4
print(f1 * f2)          # → 3/8
print(f1 / f2)          # → 3/2
print(f1 ** 2)          # → 9/16

# Mixed operations with integers
print(f1 + 2)           # → 11/4
print(2 + f1)           # → 11/4  (reverse operation)
print(10 - f2)          # → 19/2

# Comparisons
print(f1 > f2)          # → True
print(f1 == Fraction(6, 8))  # → True (both simplify to 3/4)

# Type conversions
print(float(f1))        # → 0.75
print(int(f3))          # → 2  (truncates)

# Utility methods
print(f1.reciprocal())  # → 4/3
print(f3.to_mixed())    # → '2 and 1/3'

# Auto-simplification
print(Fraction(10, 20)) # → 1/2
print(Fraction(2, -6))  # → -1/3 (sign always on numerator)
```

---

## 🧠 Magic Methods Used

| Magic Method     | Triggered By              | What It Does                              |
|------------------|---------------------------|-------------------------------------------|
| `__init__`       | `Fraction(3, 4)`          | Constructor — validates and simplifies    |
| `__str__`        | `print(f)`, `str(f)`      | Human-readable: `"3/4"`                   |
| `__repr__`       | `repr(f)`, REPL output    | Dev-friendly: `"Fraction(3, 4)"`          |
| `__add__`        | `f1 + f2`                 | Addition                                  |
| `__sub__`        | `f1 - f2`                 | Subtraction                               |
| `__mul__`        | `f1 * f2`                 | Multiplication                            |
| `__truediv__`    | `f1 / f2`                 | Division                                  |
| `__pow__`        | `f1 ** n`                 | Exponentiation (integer powers)           |
| `__radd__`       | `2 + f1`                  | Reverse add (int on the left)             |
| `__rsub__`       | `2 - f1`                  | Reverse subtract                          |
| `__rmul__`       | `3 * f1`                  | Reverse multiply                          |
| `__rtruediv__`   | `3 / f1`                  | Reverse divide                            |
| `__neg__`        | `-f1`                     | Negation                                  |
| `__abs__`        | `abs(f1)`                 | Absolute value                            |
| `__eq__`         | `f1 == f2`                | Equality check                            |
| `__ne__`         | `f1 != f2`                | Inequality check                          |
| `__lt__`         | `f1 < f2`                 | Less than                                 |
| `__le__`         | `f1 <= f2`                | Less than or equal                        |
| `__gt__`         | `f1 > f2`                 | Greater than                              |
| `__ge__`         | `f1 >= f2`                | Greater than or equal                     |
| `__float__`      | `float(f1)`               | Convert to float                          |
| `__int__`        | `int(f1)`                 | Convert to int (truncates)                |
| `__bool__`       | `if f1:`                  | Truthiness (False only when numerator=0)  |

---

## 📁 Project Structure

```
fraction-datatype/
│
├── fraction.py      # Main source file — the Fraction class + demo
└── README.md        # This file
```

---

## 💡 Key OOP Concepts Demonstrated

- **Encapsulation** — Internal state (`num`, `den`) is managed and validated inside the class.
- **Operator Overloading** — Standard Python operators work naturally with `Fraction` objects.
- **Type Coercion** — The helper `_to_fraction()` converts plain integers so mixed operations (`Fraction + int`) work seamlessly.
- **Invariant Maintenance** — The fraction is always stored in its simplest form with the sign on the numerator; this is enforced in `__init__`.

---

## 🛡️ Error Handling

```python
Fraction(1, 0)      # → ValueError: Denominator cannot be zero
Fraction(1.5, 3)    # → TypeError: Numerator and Denominator must be integers
Fraction(0).reciprocal()   # → ZeroDivisionError: Cannot take reciprocal of zero
f1 / Fraction(0)    # → ZeroDivisionError: Cannot divide by zero
```

---

## 📚 Learning Goals

If you're reading this to learn, here's what to focus on:

1. Read `__init__` first — understand how a fraction is stored and auto-simplified.
2. Look at `__add__` and `__radd__` together — notice how reverse methods make `int + Fraction` work.
3. Compare `__str__` vs `__repr__` — two different purposes for string output.
4. Study `__eq__` and `__lt__` — see the cross-multiplication trick for comparing fractions.

---

## 📝 License

This project is open for learning and experimentation. Feel free to fork and extend it!
