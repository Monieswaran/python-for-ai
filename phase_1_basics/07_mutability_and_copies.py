"""
07 - MUTABILITY, REFERENCES, COPIES                       (tracker: Python row 2)

WHY FOR AI: chat history and config are shared between functions. If one function
changes them by accident, a later model call gets wrong input and no error is shown.

THE ONE IDEA: a variable is a label tied to an object, not a box holding a value.
`b = a` ties a second label to the SAME object. It never copies.

    Cannot change:  int, float, bool, str, tuple, None
    Can change:     list, dict, set, and most objects of your own classes

COMING FROM JAVASCRIPT
    Same reference rules as JS arrays and objects.
    { ...obj }                dict(d) or d.copy()        shallow copy
    [...arr]                  items[:] or items.copy()   shallow copy
    structuredClone(x)        copy.deepcopy(x)           deep copy

TRAPS
    1. A shallow copy still SHARES the inner lists and dicts.
    2. [[0] * 2] * 3 makes three labels for ONE inner list.
    3. A default argument is created once: def f(x, items=[]) remembers old calls.
       Write items=None and create the list inside. (More in phase 2.)
    4. A tuple cannot change, but a list inside a tuple can.
    5. a += [1] changes the list itself. a = a + [1] makes a new list.
"""

import copy


def lesson():
    print("--- two labels, one object")
    a = [1, 2]
    b = a
    b.append(3)
    print(a, a is b)                        # [1, 2, 3] True

    print("--- a function gets the same object, not a copy")

    def change(items):
        items.append("changed")             # visible outside
        items = ["new"]                     # only moves the local label
        items.append("not visible")

    data = []
    change(data)
    print(data)                             # ['changed']

    print("--- shallow versus deep")
    config = {"model": "small", "params": {"temperature": 0.2}}
    shallow, deep = config.copy(), copy.deepcopy(config)
    config["model"] = "large"
    config["params"]["temperature"] = 0.9
    print(shallow)          # model stays small, but temperature became 0.9
    print(deep)             # fully independent

    print("--- the repeated list trap")
    grid = [[0] * 2] * 3
    grid[0][0] = 1
    print(grid)                             # [[1, 0], [1, 0], [1, 0]]

    print("--- the default argument trap")

    def remember(item, items=[]):           # wrong on purpose
        items.append(item)
        return items

    remember("a")
    print(remember("b"))                    # ['a', 'b']   expected just ['b']

    print("--- += on a shared list")
    x = [1]
    y = x
    x += [2]                                # same object: y sees it
    x = x + [3]                             # new object: y does not
    print(x, y)                             # [1, 2, 3] [1, 2]


# ---------------------------------------------------------------- EXERCISES


def with_message(history, message):
    """Return a NEW list with message at the end. history must not change."""
    raise NotImplementedError


def make_grid(rows, cols):
    """rows x cols of zeros where every row is a separate list."""
    raise NotImplementedError


def with_temperature(config, value):
    """config looks like {"model": ..., "params": {"temperature": ...}}.
    Return a changed copy. The original must stay the same at every level.
    """
    raise NotImplementedError


def collect(item, items=None):
    """Fixed version of remember(): append item to items and return it.
    When items is not given, start with a fresh list on every call.
    """
    raise NotImplementedError


def predict():
    """Work this out on paper, without running it. Return the final value of a.

        a = [1, 2]
        b = a
        c = a[:]
        b.append(3)
        c.append(4)
        a = a + [5]
    """
    raise NotImplementedError


def _history_safe():
    old = ["a"]
    return with_message(old, "b"), old


def _grid_safe():
    grid = make_grid(2, 2)
    grid[0][0] = 1
    return grid


def _config_safe():
    old = {"model": "s", "params": {"temperature": 0.2}}
    new = with_temperature(old, 0.9)
    return new["params"]["temperature"], old["params"]["temperature"], new["model"]


def _collect_fresh():
    collect("a")
    return collect("b")


def _collect_existing():
    items = ["x"]
    collect("y", items)
    return items


CHECKS = [
    ("with_message", _history_safe, (["a", "b"], ["a"])),
    ("make_grid", _grid_safe, [[1, 0], [0, 0]]),
    ("with_temperature", _config_safe, (0.9, 0.2, "s")),
    ("collect starts fresh", _collect_fresh, ["b"]),
    ("collect uses the given list", _collect_existing, ["x", "y"]),
    ("predict", lambda: predict(), [1, 2, 3, 5]),
]

# INTERVIEW
#   Q1. Is Python pass-by-value or pass-by-reference?
#   Q2. Shallow copy versus deep copy, with an example where it matters.
#   Q3. What is wrong with def f(items=[])? How do you fix it?
#
# MY NOTES:
#

if __name__ == "__main__":
    lesson()
