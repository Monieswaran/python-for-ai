"""Solutions for 07. Try each exercise for 15-20 minutes before looking."""

import copy


def with_message(history, message):
    return [*history, message]


def make_grid(rows, cols):
    return [[0] * cols for _ in range(rows)]


def with_temperature(config, value):
    new = copy.deepcopy(config)
    new["params"]["temperature"] = value
    return new


def collect(item, items=None):
    if items is None:                   # not `if not items`: [] may be the caller's list
        items = []
    items.append(item)
    return items


def predict():
    # b is the same list as a, so append(3) shows in a. c is a separate copy.
    # a + [5] makes a new list [1, 2, 3, 5] and moves the label a to it.
    return [1, 2, 3, 5]


# Q1. Neither name fits well: the function gets a reference to the same object
#     ("pass by object reference"). Changing the object is visible outside; assigning
#     a new object to the parameter is not.
# Q2. Shallow copies the outer container only; inner lists and dicts are shared. For a
#     config with a nested "params" dict, a shallow copy still leaks changes.
# Q3. The default list is created once, when def runs, and shared by all calls.
#     Use items=None and create the list inside the function.
