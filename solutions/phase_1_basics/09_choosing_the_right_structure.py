"""Solutions for 09. Try each exercise for 15-20 minutes before looking."""

from collections import deque


def new_documents(incoming, stored):
    stored = set(stored)                # O(n) once, then every lookup is O(1)
    return [doc for doc in incoming if doc not in stored]


def first_repeat(items):
    seen = set()
    for item in items:
        if item in seen:
            return item
        seen.add(item)
    return None


def attach_names(orders, users):
    names = {user["id"]: user["name"] for user in users}
    return [(names.get(o["user_id"], "unknown"), o["total"]) for o in orders]


def keep_recent(stream, n):
    return list(deque(stream, maxlen=n))


def big_o_quiz():
    return {
        "x in my_list": "O(n)",
        "my_dict[key]": "O(1)",
        "sorted(my_list)": "O(n log n)",
        "for a in xs: for b in xs": "O(n^2)",
    }


# Q1. Hidden nested work: `x in list` in a loop, list.pop(0) in a loop, or joining two
#     lists with two loops. Then measure with a profiler instead of guessing.
# Q2. When it is very small, when you need order, repeats or an index, or when the
#     items are not hashable.
# Q3. A list keeps its items side by side, so removing the first one moves all the
#     others. A deque is built to add and remove at both ends.
