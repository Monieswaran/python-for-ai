"""Solutions for 06. Try each exercise for 15-20 minutes before looking."""


def unique_in_order(items):
    seen = set()
    result = []
    for item in items:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result


def missing_fields(required, payload):
    return sorted(set(required) - set(payload))


def similarity(text_a, text_b):
    a, b = set(text_a.lower().split()), set(text_b.lower().split())
    if not a | b:
        return 0.0
    return round(len(a & b) / len(a | b), 2)


def precision_recall(found, relevant):
    found, relevant = set(found), set(relevant)
    hits = len(found & relevant)
    precision = round(hits / len(found), 2) if found else 0.0
    recall = round(hits / len(relevant), 2) if relevant else 0.0
    return precision, recall


# Q1. A set uses hashing and goes almost straight to the item: O(1) on average.
#     A list is checked one item after another: O(n).
# Q2. list(dict.fromkeys(items)), or a loop with a `seen` set.
# Q3. Precision: of the documents I returned, how many were right? Recall: of all the
#     right documents, how many did I return? Returning more usually raises recall
#     and lowers precision.
