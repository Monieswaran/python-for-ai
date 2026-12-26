"""
06 - SETS                                                 (tracker: Python row 3)

WHY FOR AI: removing duplicate documents, checking required fields in a model's
JSON, and comparing which documents were found with which should have been found.

COMING FROM JAVASCRIPT
    new Set([1, 2])           {1, 2}   or   set([1, 2])
    s.has(x)                  x in s
    s.size                    len(s)
    s.delete(x)               s.discard(x)    (remove(x) raises if missing)

    a | b   in either         a & b   in both
    a - b   only in a         a ^ b   in exactly one
    a <= b  every item of a is in b

TRAPS
    1. {} is an empty DICT. Use set().
    2. A set has no reliable order. Never write code that depends on it.
    3. Items must be hashable: a list or dict cannot go in. Use a tuple.
    4. set("abc") splits the string into letters: {'a', 'b', 'c'}.
"""


def lesson():
    print("--- duplicates disappear")
    print(len({"a.pdf", "b.pdf", "a.pdf"}))     # 2
    print(type({}).__name__, type(set()).__name__)  # dict set

    print("--- set math (sorted only so that the printout is stable)")
    found, relevant = {"d1", "d2", "d3"}, {"d2", "d3", "d4"}
    print(sorted(found & relevant))         # ['d2', 'd3']        correct hits
    print(sorted(relevant - found))         # ['d4']              missed
    print(sorted(found - relevant))         # ['d1']              wrong hits
    print(sorted(found | relevant))         # everything

    print("--- this is exactly how search quality is measured")
    hits = found & relevant
    print("precision", round(len(hits) / len(found), 2))    # 0.67
    print("recall   ", round(len(hits) / len(relevant), 2)) # 0.67

    print("--- subset: are all required fields there?")
    print({"name", "age"} <= {"name", "age", "city"})       # True

    print("--- dict.fromkeys removes duplicates AND keeps the order")
    print(list(dict.fromkeys(["b", "a", "b"])))             # ['b', 'a']


# ---------------------------------------------------------------- EXERCISES


def unique_in_order(items):
    """Remove duplicates, keep first-seen order. Use a loop and a `seen` set."""
    raise NotImplementedError


def missing_fields(required, payload):
    """Sorted list of required names that are not keys of the payload dict.
    (["name", "age"], {"name": "A"}) -> ["age"]
    """
    raise NotImplementedError


def similarity(text_a, text_b):
    """Jaccard similarity of the words: shared words / all different words.
    Ignore case. Round to 2 decimals. If both texts are empty return 0.0.
    ("the cat sat", "the cat ran") -> 0.5
    """
    raise NotImplementedError


def precision_recall(found, relevant):
    """Return (precision, recall) for two lists, each rounded to 2 decimals.
    Use 0.0 when you would divide by zero.
    """
    raise NotImplementedError


CHECKS = [
    ("unique_in_order", lambda: unique_in_order(["b", "a", "b", "c", "a"]), ["b", "a", "c"]),
    ("missing_fields", lambda: missing_fields(["name", "zip", "age"], {"name": "A"}),
     ["age", "zip"]),
    ("missing_fields none", lambda: missing_fields(["name"], {"name": None}), []),
    ("similarity", lambda: similarity("the cat sat", "The cat ran"), 0.5),
    ("similarity empty", lambda: similarity("", ""), 0.0),
    ("precision_recall", lambda: precision_recall(["d1", "d2"], ["d2", "d3", "d4", "d5"]),
     (0.5, 0.25)),
    ("precision_recall nothing found", lambda: precision_recall([], ["d1"]), (0.0, 0.0)),
]

# INTERVIEW
#   Q1. Why is `x in my_set` faster than `x in my_list`?
#   Q2. How do you remove duplicates and keep the order?
#   Q3. Explain precision and recall for a document search.
#
# MY NOTES:
#

if __name__ == "__main__":
    lesson()
