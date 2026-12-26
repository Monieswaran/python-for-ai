"""Solutions for 04. Try each exercise for 15-20 minutes before looking."""


def top_k(scores, k):
    return sorted(scores, reverse=True)[:k]


def last_messages(history, n):
    # history[-0:] would return everything, so handle 0 on its own.
    return history[-n:] if n > 0 else []


def make_batches(items, size):
    batches = []
    for start in range(0, len(items), size):
        batches.append(items[start:start + size])
    return batches


def rank_results(results):
    return sorted(results, key=lambda result: (-result[1], result[0]))


def split_system(messages):
    first, *rest = messages
    return first, rest


# Q1. List: many items of the same kind, may change. Tuple: one fixed record, can be
#     a dict key when its items are hashable, and shows it is not meant to change.
# Q2. sort() changes the list and returns None. sorted() takes any iterable and
#     returns a new list. Both are stable: equal items keep their order.
# Q3. append O(1) on average, pop() O(1), pop(0) O(n), `x in items` O(n).
