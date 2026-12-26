"""Solutions for 05. Try each exercise for 15-20 minutes before looking."""


def count_words(words):
    counts = {}
    for word in words:
        counts[word] = counts.get(word, 0) + 1
    return counts


def group_by_role(messages):
    groups = {}
    for message in messages:
        groups.setdefault(message["role"], []).append(message["content"])
    return groups


def tokens_per_model(calls):
    totals = {}
    for call in calls:
        # .get("tokens", 0) is not enough: the value itself can be None.
        tokens = call.get("tokens") or 0
        totals[call["model"]] = totals.get(call["model"], 0) + tokens
    return totals


def reply_text(response):
    choices = response.get("choices")
    if not choices:                     # missing, None or empty
        return None
    message = choices[0].get("message") or {}
    return message.get("content")


def with_defaults(config):
    return {"temperature": 0.7, "max_tokens": 1000} | config


# Q1. hash(key) gives a number that points almost straight to the slot, so the time
#     does not grow with the size of the dict (average case).
# Q2. Anything hashable. A list can change, so its hash would change too and the dict
#     could no longer find it.
# Q3. Use d["x"] when a missing key means a bug: fail early and loudly. Use get() when
#     missing is normal and you have a sensible fallback.
