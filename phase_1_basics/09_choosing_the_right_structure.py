"""
09 - CHOOSING THE RIGHT STRUCTURE (BIG-O)                 (tracker: Python row 3)

WHY FOR AI: comparing 20,000 new documents with 20,000 stored ones takes seconds
with a list and milliseconds with a set. This is also the base of all DSA practice.

COST OF COMMON OPERATIONS (n = number of items, average case)
                        list        dict / set      deque
    x in c              O(n)        O(1)            O(n)
    get by index        O(1)        -               O(n) in the middle
    get by key          -           O(1)            -
    add at the end      O(1)        O(1)            O(1)
    add/remove at front O(n)        -               O(1)
    sort                O(n log n)  -               -

    O(1) = same time for any size.  O(n) = 10x the data, 10x the time.
    O(n^2) = 10x the data, 100x the time. Usually a loop hidden inside a loop.

HOW TO CHOOSE
    Order matters, may repeat ............ list
    Fixed record, or a dict key .......... tuple
    Look something up by name or id ...... dict
    "Have I seen this?" / no duplicates .. set
    Add and remove at both ends .......... collections.deque

TRAPS
    1. `x in some_list` inside a loop is a hidden O(n^2).
    2. list.pop(0) in a loop is also O(n^2). Use deque.popleft().
"""

import time
from collections import deque


def _seconds(work):
    start = time.perf_counter()
    work()
    return time.perf_counter() - start


def lesson():
    print("--- 'x in list' versus 'x in set', 2,000 lookups in 20,000 items")
    items = list(range(20_000))
    as_set = set(items)
    slow = _seconds(lambda: [(-n) in items for n in range(1, 2_001)])
    fast = _seconds(lambda: [(-n) in as_set for n in range(1, 2_001)])
    print(f"list {slow * 1000:.1f} ms   set {fast * 1000:.3f} ms")

    print("--- an index: build a dict once, then every lookup is instant")
    users = [{"id": 7, "name": "Asha"}, {"id": 9, "name": "Ravi"}]
    by_id = {user["id"]: user for user in users}
    print(by_id[9]["name"])                 # Ravi

    print("--- deque: fast at both ends, and maxlen drops old items by itself")
    recent = deque(maxlen=3)
    for message in ["m1", "m2", "m3", "m4"]:
        recent.append(message)
    print(list(recent))                     # ['m2', 'm3', 'm4']
    print(recent.popleft(), list(recent))   # m2 ['m3', 'm4']


# ---------------------------------------------------------------- EXERCISES


def new_documents(incoming, stored):
    """Ids in incoming that are not in stored, in order. Must be fast for
    20,000 x 20,000 ids: the check fails if it takes more than 1 second.
    """
    raise NotImplementedError


def first_repeat(items):
    """The first item that was already seen, or None. One pass only.
    ["a", "b", "c", "b", "a"] -> "b"
    """
    raise NotImplementedError


def attach_names(orders, users):
    """Join two lists by id without a loop inside a loop.
    orders [{"user_id": 7, "total": 50}], users [{"id": 7, "name": "Asha"}]
    -> [("Asha", 50)].  Unknown user -> "unknown".
    """
    raise NotImplementedError


def keep_recent(stream, n):
    """The last n items of any iterable, as a list, storing at most n items."""
    raise NotImplementedError


def big_o_quiz():
    """Fill in the four answers using "O(1)", "O(n)", "O(n log n)" or "O(n^2)".
    Then delete the raise line.
    """
    raise NotImplementedError
    return {
        "x in my_list": "",
        "my_dict[key]": "",
        "sorted(my_list)": "",
        "for a in xs: for b in xs": "",
    }


def _speed():
    incoming = list(range(20_000, 40_000))
    stored = list(range(20_000))
    start = time.perf_counter()
    count = len(new_documents(incoming, stored))
    return count, time.perf_counter() - start < 1


CHECKS = [
    ("new_documents", lambda: new_documents(["c", "a", "d"], ["a", "b"]), ["c", "d"]),
    ("new_documents is fast", _speed, (20_000, True)),
    ("first_repeat", lambda: first_repeat(["a", "b", "c", "b", "a"]), "b"),
    ("first_repeat none", lambda: first_repeat([1, 2, 3]), None),
    ("attach_names", lambda: attach_names(
        [{"user_id": 7, "total": 50}, {"user_id": 1, "total": 5}],
        [{"id": 7, "name": "Asha"}]), [("Asha", 50), ("unknown", 5)]),
    ("keep_recent", lambda: keep_recent(iter(range(10)), 3), [7, 8, 9]),
    ("big_o_quiz", lambda: big_o_quiz(), {
        "x in my_list": "O(n)",
        "my_dict[key]": "O(1)",
        "sorted(my_list)": "O(n log n)",
        "for a in xs: for b in xs": "O(n^2)",
    }),
]

# INTERVIEW
#   Q1. Your script slowed down badly when the data grew 10x. What do you look for?
#   Q2. When is a list better than a set even for lookups?
#   Q3. Why is deque.popleft() faster than list.pop(0)?
#
# MY NOTES:
#

if __name__ == "__main__":
    lesson()
