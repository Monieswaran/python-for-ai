"""
01 - VARIABLES, TYPES, TRUTHINESS                         (tracker: Python row 1)

WHY FOR AI: model settings, token counts and API replies are all plain Python
values. Most early bugs are None, 0 and "" being treated as the same thing.

COMING FROM JAVASCRIPT
    let / const x = 5         x = 5            (no keyword; UPPER_CASE = constant by habit)
    null, undefined           None             (only one "nothing")
    true / false              True / False
    ===                       ==               (Python == never converts "1" to 1)
    a ?? b                    a if a is not None else b
    a || b,  a && b,  !a      a or b,  a and b,  not a
    { } blocks                indentation (4 spaces)

TRAPS
    1. Empty [] and {} are falsy in Python. In JavaScript they are truthy.
    2. `x or default` also replaces 0 and "". Use `is None` when 0 is valid.
    3. `==` compares values, `is` compares identity. Use `is` only for None.
    4. / always gives a float (4 / 2 is 2.0). // rounds DOWN (-7 // 2 is -4).
    5. 0.1 + 0.2 != 0.3, same as JavaScript. Compare with math.isclose.
"""

import math


def lesson():
    print("--- a variable is a name for an object; the object has the type")
    x = 5
    print(type(x).__name__)                 # int
    x = "five"                              # allowed: the name now points elsewhere
    print(type(x).__name__)                 # str

    print("--- the basic types")
    for value in (42, 3.14, True, "hi", None):
        print(repr(value), "->", type(value).__name__)
    print(2 ** 100)                         # ints never overflow

    print("--- converting is always explicit")
    print(int("42") + 1)                    # 43     ("42" + 1 is a TypeError)
    print(str(42) + "1")                    # 421
    print(int(3.9))                         # 3      cuts, does not round

    print("--- division")
    print(7 / 2, 7 // 2, 7 % 2)             # 3.5 3 1
    print(divmod(7, 2))                     # (3, 1) both at once
    print(-7 // 2)                          # -4     rounds down, not toward zero

    print("--- falsy values: everything else is truthy")
    for value in (0, 0.0, "", None, [], {}, False):
        print(f"bool({value!r}) = {bool(value)}")

    print("--- 'or' returns one of the values, not True/False")
    print("" or "default")                  # default
    temperature = 0
    print(temperature or 0.7)               # 0.7    BUG: 0 was a valid setting
    print(temperature if temperature is not None else 0.7)   # 0

    print("--- == versus is")
    a, b = [1, 2], [1, 2]
    print(a == b, a is b)                   # True False

    print("--- floats")
    print(0.1 + 0.2 == 0.3)                 # False
    print(math.isclose(0.1 + 0.2, 0.3))     # True


# ---------------------------------------------------------------- EXERCISES
# Replace each `raise NotImplementedError`, then run: python run.py 1 --check


def type_name(value):
    """Return the type of value as text. type_name(3.5) -> "float"."""
    raise NotImplementedError


def batches_needed(total, size):
    """Return (full_batches, left_over). batches_needed(10, 3) -> (3, 1)."""
    raise NotImplementedError


def request_cost(tokens, price_per_million):
    """Cost of a request, rounded to 6 decimals. (1500, 3.0) -> 0.0045."""
    raise NotImplementedError


def is_blank(text):
    """True if text is None, empty, or only spaces. Must return a real bool."""
    raise NotImplementedError


def choose_temperature(value):
    """Return value, or 0.7 if value is None. 0 is a valid temperature!"""
    raise NotImplementedError


CHECKS = [
    ("type_name(3.5)", lambda: type_name(3.5), "float"),
    ("type_name(None)", lambda: type_name(None), "NoneType"),
    ("batches_needed(10, 3)", lambda: batches_needed(10, 3), (3, 1)),
    ("batches_needed(9, 3)", lambda: batches_needed(9, 3), (3, 0)),
    ("request_cost(1500, 3.0)", lambda: request_cost(1500, 3.0), 0.0045),
    ("is_blank(None)", lambda: is_blank(None), True),
    ("is_blank('   ')", lambda: is_blank("   "), True),
    ("is_blank('hi')", lambda: is_blank("hi"), False),
    ("choose_temperature(None)", lambda: choose_temperature(None), 0.7),
    ("choose_temperature(0)", lambda: choose_temperature(0), 0),
]

# INTERVIEW: answer out loud first; model answers are in the solution file.
#   Q1. What is the difference between == and is?
#   Q2. Which values are falsy in Python?
#   Q3. Is Python strongly typed or weakly typed? Static or dynamic?
#
# MY NOTES:
#

if __name__ == "__main__":
    lesson()
