"""
04 - LISTS AND TUPLES                                     (tracker: Python row 3)

WHY FOR AI: chat history is a list of messages, an embedding is a list of floats,
and search results are a list of (document, score) tuples.

COMING FROM JAVASCRIPT
    arr.push(x)               items.append(x)
    arr.push(...other)        items.extend(other)
    [...a, ...b]              [*a, *b]   or   a + b
    arr.slice(-3)             items[-3:]
    const [a, ...rest] = arr  a, *rest = items
    arr.sort((a, b) => ...)   items.sort(key=...)    (a key, not a comparison)

    A tuple is a fixed list: (x, y). Use it for "one record" or a dict key.

TRAPS
    1. items.sort() changes the list and returns None. sorted(items) returns a new one.
       So `items = items.sort()` destroys your data.
    2. items[-n:] with n = 0 returns EVERYTHING, because -0 is 0.
    3. (5) is just 5. A one-item tuple needs a comma: (5,)
    4. append([1, 2]) adds one item that is a list. extend([1, 2]) adds two items.
    5. pop(0) and insert(0, x) are slow: every other item has to move.
"""


def lesson():
    print("--- build and change")
    items = [3, 1]
    items.append(2)
    items.extend([5, 4])
    print(items)                            # [3, 1, 2, 5, 4]
    print(items.pop(), items)               # 4 [3, 1, 2, 5]
    items[0] = 30
    print(items, 5 in items, items.index(5))    # [30, 1, 2, 5] True 3

    print("--- sort versus sorted")
    numbers = [3, 1, 2]
    print(sorted(numbers), numbers)         # [1, 2, 3] [3, 1, 2]
    print(numbers.sort(), numbers)          # None [1, 2, 3]

    print("--- sort by a key; a tuple key sorts by several things")
    results = [("doc_b", 0.7), ("doc_c", 0.9), ("doc_a", 0.7)]
    print(sorted(results, key=lambda r: r[1], reverse=True))
    print(sorted(results, key=lambda r: (-r[1], r[0])))    # score down, name up

    print("--- unpacking")
    first, *middle, last = [1, 2, 3, 4]
    print(first, middle, last)              # 1 [2, 3] 4
    a, b = 1, 2
    a, b = b, a                             # swap without a temporary variable
    print(a, b)                             # 2 1

    print("--- slices make a new list")
    history = ["m1", "m2", "m3", "m4"]
    print(history[-2:], history[:2], history[::2])
    n = 0
    print(history[-n:])                     # everything, not [] (trap 2)

    print("--- tuples")
    point = (12.9, 80.2)
    lat, lon = point
    print(lat, lon, type((5)).__name__, type((5,)).__name__)   # ... int tuple
    try:
        point[0] = 1
    except TypeError as error:
        print("TypeError:", error)


# ---------------------------------------------------------------- EXERCISES


def top_k(scores, k):
    """The k highest scores, highest first. Must not change the input list."""
    raise NotImplementedError


def last_messages(history, n):
    """The last n messages as a list. n = 0 must give []."""
    raise NotImplementedError


def make_batches(items, size):
    """Split into lists of at most size. ([1,2,3,4,5], 2) -> [[1,2],[3,4],[5]]"""
    raise NotImplementedError


def rank_results(results):
    """Sort (name, score) tuples: highest score first, ties by name A to Z."""
    raise NotImplementedError


def split_system(messages):
    """Return (first message, list of the rest). Use star unpacking.
    ["sys", "a", "b"] -> ("sys", ["a", "b"])
    """
    raise NotImplementedError


def _top_k_keeps_input():
    data = [1, 3, 2]
    top_k(data, 2)
    return data


CHECKS = [
    ("top_k", lambda: top_k([0.2, 0.9, 0.5], 2), [0.9, 0.5]),
    ("top_k leaves the input alone", _top_k_keeps_input, [1, 3, 2]),
    ("last_messages 2", lambda: last_messages(["a", "b", "c"], 2), ["b", "c"]),
    ("last_messages 0", lambda: last_messages(["a", "b", "c"], 0), []),
    ("last_messages more than exist", lambda: last_messages(["a"], 5), ["a"]),
    ("make_batches", lambda: make_batches([1, 2, 3, 4, 5], 2), [[1, 2], [3, 4], [5]]),
    ("make_batches empty", lambda: make_batches([], 3), []),
    ("rank_results", lambda: rank_results([("b", 0.7), ("c", 0.9), ("a", 0.7)]),
     [("c", 0.9), ("a", 0.7), ("b", 0.7)]),
    ("split_system", lambda: split_system(["sys", "a", "b"]), ("sys", ["a", "b"])),
    ("split_system alone", lambda: split_system(["sys"]), ("sys", [])),
]

# INTERVIEW
#   Q1. List versus tuple: when do you use each?
#   Q2. What is the difference between sort() and sorted()?
#   Q3. Cost of append, pop(), pop(0), and `x in items`?
#
# MY NOTES:
#

if __name__ == "__main__":
    lesson()
