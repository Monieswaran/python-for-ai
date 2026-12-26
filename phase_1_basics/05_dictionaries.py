"""
05 - DICTIONARIES                                         (tracker: Python row 3)

WHY FOR AI: every API request and response becomes a dict. Reading nested data
that may be missing, without crashing, is a skill you use every day.

COMING FROM JAVASCRIPT
    obj.name                  d["name"]          (no dot access)
    obj.missing  (undefined)  d["missing"] raises KeyError;  d.get("missing") -> None
    obj.x ?? 0                d.get("x", 0)      (but see trap 1)
    "x" in obj                "x" in d
    { ...a, ...b }            {**a, **b}   or   a | b
    Object.entries(obj)       d.items()
    delete obj.x              del d["x"]   or   d.pop("x", None)

    Keys can be any hashable (unchangeable) value: str, int, tuple. Not a list.

TRAPS
    1. d.get("x", 0) returns None if the key EXISTS with the value None.
       APIs often send null, so write `d.get("x") or 0` when 0 is a fine fallback.
    2. Looping over a dict gives keys only. Use .items() for pairs.
    3. Adding or deleting keys while looping raises RuntimeError.
    4. {} is an empty dict. An empty set is set().
"""


def lesson():
    print("--- read and write")
    config = {"model": "small", "temperature": 0.2}
    config["max_tokens"] = 500
    print(config["model"], config.get("top_p"), config.get("top_p", 1.0))
    try:
        config["top_p"]
    except KeyError as error:
        print("KeyError:", error)           # KeyError: 'top_p'

    print("--- loop")
    for key, value in config.items():       # insertion order is kept
        print(key, "=", value)

    print("--- merge: the right side wins")
    print(config | {"temperature": 0.9})
    print(config["temperature"])            # 0.2   the original did not change

    print("--- counting and grouping, the two patterns to know by heart")
    counts = {}
    for word in ["a", "b", "a"]:
        counts[word] = counts.get(word, 0) + 1
    print(counts)                           # {'a': 2, 'b': 1}
    groups = {}
    for word in ["apple", "bat", "ant"]:
        groups.setdefault(word[0], []).append(word)
    print(groups)                           # {'a': ['apple', 'ant'], 'b': ['bat']}

    print("--- key exists but the value is None (trap 1)")
    usage = {"tokens": None}
    print(usage.get("tokens", 0), usage.get("tokens") or 0)     # None 0

    print("--- safe nested read")
    response = {"user": {"name": "Asha"}}
    print(response.get("user", {}).get("city", "unknown"))      # unknown

    print("--- sort a dict by value")
    print(sorted(counts.items(), key=lambda pair: pair[1], reverse=True))

    print("--- a tuple can be a key, a list cannot")
    cache = {("small", "hi"): "cached reply"}
    print(cache[("small", "hi")])
    try:
        {[1, 2]: "x"}
    except TypeError as error:
        print("TypeError:", error)


# ---------------------------------------------------------------- EXERCISES
# Use plain dicts here. Counter and defaultdict come in phase 4.


def count_words(words):
    """["a", "b", "a"] -> {"a": 2, "b": 1}"""
    raise NotImplementedError


def group_by_role(messages):
    """Group message contents by role, keeping the order.
    [{"role": "user", "content": "hi"}, ...] -> {"user": ["hi", ...], ...}
    """
    raise NotImplementedError


def tokens_per_model(calls):
    """Total tokens per model. A call may miss "tokens" or have None: count it as 0.
    [{"model": "a", "tokens": 5}, {"model": "a", "tokens": None}] -> {"a": 5}
    """
    raise NotImplementedError


def reply_text(response):
    """Return response["choices"][0]["message"]["content"], or None if any part
    is missing or the choices list is empty. Must never crash.
    """
    raise NotImplementedError


def with_defaults(config):
    """Return a NEW dict: config on top of {"temperature": 0.7, "max_tokens": 1000}."""
    raise NotImplementedError


CHECKS = [
    ("count_words", lambda: count_words(["a", "b", "a"]), {"a": 2, "b": 1}),
    ("group_by_role", lambda: group_by_role([
        {"role": "user", "content": "hi"},
        {"role": "assistant", "content": "hello"},
        {"role": "user", "content": "bye"},
    ]), {"user": ["hi", "bye"], "assistant": ["hello"]}),
    ("tokens_per_model", lambda: tokens_per_model([
        {"model": "a", "tokens": 5}, {"model": "b"},
        {"model": "a", "tokens": None}, {"model": "a", "tokens": 7},
    ]), {"a": 12, "b": 0}),
    ("reply_text ok", lambda: reply_text(
        {"choices": [{"message": {"content": "hey"}}]}), "hey"),
    ("reply_text empty choices", lambda: reply_text({"choices": []}), None),
    ("reply_text empty dict", lambda: reply_text({}), None),
    ("reply_text no message", lambda: reply_text({"choices": [{}]}), None),
    ("with_defaults", lambda: with_defaults({"temperature": 0}),
     {"temperature": 0, "max_tokens": 1000}),
]

# INTERVIEW
#   Q1. How does a dict find a key so fast? (hashing)
#   Q2. What can be a dict key, and why not a list?
#   Q3. d["x"] versus d.get("x"): when do you want the crash?
#
# MY NOTES:
#

if __name__ == "__main__":
    lesson()
