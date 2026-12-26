"""
08 - COMPREHENSIONS AND GENERATOR EXPRESSIONS             (tracker: Python row 4)

WHY FOR AI: turning rows into prompts, filtering documents, and pulling one field
out of 1,000 results. You will see comprehensions in nearly every AI codebase.

COMING FROM JAVASCRIPT
    arr.map(x => x * 2)                    [x * 2 for x in items]
    arr.filter(x => x > 0)                 [x for x in items if x > 0]
    arr.filter(...).map(...)               [x * 2 for x in items if x > 0]
    arr.some(...) / arr.every(...)         any(... for x in items) / all(...)
    arr.reduce((a, b) => a + b, 0)         sum(items)

    [ ... ]   list, built now, all in memory
    { k: v }  dict        { ... }  set
    ( ... )   generator: makes one item at a time, uses almost no memory

TRAPS
    1. A generator can be used only ONCE. The second loop gets nothing.
    2. `if` at the end filters. `x if c else y` at the front chooses a value.
    3. Nested loops read left to right, the same order as normal for loops.
    4. If it does not fit on one or two lines, write a normal loop.
"""

import sys


def lesson():
    numbers = [1, 2, 3, 4]

    print("--- the same thing twice")
    result = []
    for n in numbers:
        if n % 2 == 0:
            result.append(n * n)
    print(result)                                       # [4, 16]
    print([n * n for n in numbers if n % 2 == 0])       # [4, 16]

    print("--- filter at the end, choose at the front")
    print(["even" if n % 2 == 0 else "odd" for n in numbers])

    print("--- dict and set versions")
    names = ["alpha", "bob", "carl"]
    print({name: len(name) for name in names})
    print({len(name) for name in names} == {5, 3, 4})   # True

    print("--- nested: outer loop first")
    pages = [["a", "b"], ["c"]]
    print([line for page in pages for line in page])    # ['a', 'b', 'c']

    print("--- list versus generator: memory")
    as_list = [n for n in range(100_000)]
    as_generator = (n for n in range(100_000))
    print(sys.getsizeof(as_list) > 100 * sys.getsizeof(as_generator))   # True

    print("--- pass a generator straight into sum / any / max")
    print(sum(len(name) for name in names))             # 12
    print(any(len(name) > 4 for name in names))         # True, stops at the first hit

    print("--- a generator runs out")
    squares = (n * n for n in numbers)
    print(list(squares), list(squares))                 # [1, 4, 9, 16] []


# ---------------------------------------------------------------- EXERCISES
# Solve each with ONE comprehension or generator expression.


def user_texts(messages):
    """Contents of the messages whose role is "user", with spaces stripped."""
    raise NotImplementedError


def parse_scores(lines):
    """["doc1:0.9", "doc2:0.4"] -> {"doc1": 0.9, "doc2": 0.4}"""
    raise NotImplementedError


def flatten(batches):
    """[[1, 2], [], [3]] -> [1, 2, 3]"""
    raise NotImplementedError


def total_characters(documents):
    """Total length of all documents, without building a list."""
    raise NotImplementedError


def label_scores(scores):
    """"keep" for scores of 0.5 or more, otherwise "drop"."""
    raise NotImplementedError


def dot(a, b):
    """Dot product: multiply matching items, then add. Use zip.
    ([1, 2, 3], [4, 5, 6]) -> 32       This is the heart of embedding search.
    """
    raise NotImplementedError


CHECKS = [
    ("user_texts", lambda: user_texts([
        {"role": "user", "content": " hi "},
        {"role": "assistant", "content": "hello"},
        {"role": "user", "content": "bye"},
    ]), ["hi", "bye"]),
    ("parse_scores", lambda: parse_scores(["doc1:0.9", "doc2:0.4"]),
     {"doc1": 0.9, "doc2": 0.4}),
    ("flatten", lambda: flatten([[1, 2], [], [3]]), [1, 2, 3]),
    ("total_characters", lambda: total_characters(["abc", "", "de"]), 5),
    ("label_scores", lambda: label_scores([0.5, 0.1]), ["keep", "drop"]),
    ("dot", lambda: dot([1, 2, 3], [4, 5, 6]), 32),
]

# INTERVIEW
#   Q1. List comprehension versus generator expression: when do you use each?
#   Q2. What happens if you loop over a generator twice?
#   Q3. How would you add up the sizes of a 50 GB file's lines?
#
# MY NOTES:
#

if __name__ == "__main__":
    lesson()
