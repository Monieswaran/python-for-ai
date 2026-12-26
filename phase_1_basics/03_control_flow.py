"""
03 - IF, FOR, WHILE, MATCH                                (tracker: Python row 1)

WHY FOR AI: an agent is a loop that calls a model, checks the reply, and decides
whether to stop. Retries, batching and routing are all control flow.

COMING FROM JAVASCRIPT
    if (a) {} else if (b) {}      if a: ... elif b: ... else: ...
    cond ? x : y                  x if cond else y
    for (const x of items)        for x in items:
    for (let i = 0; i < n; i++)   for i in range(n):
    items.forEach((x, i) => )     for i, x in enumerate(items):
    a > 1 && a < 5                1 < a < 5
    switch                        match          (no fall-through, no break)

TRAPS
    1. range(5) stops at 4.
    2. Never add or remove items of a list while looping over it. Build a new one.
    3. zip() silently stops at the shortest input. Use zip(a, b, strict=True).
    4. The loop variable still exists after the loop ends.
    5. for ... else: the else runs only if the loop did NOT hit break.
"""


def lesson():
    print("--- if / elif / else, chained comparison, one-line if")
    score = 0.82
    if score >= 0.9:
        print("high")
    elif 0.5 <= score < 0.9:
        print("medium")                     # medium
    else:
        print("low")
    print("pass" if score > 0.5 else "fail")    # pass

    print("--- range(start, stop, step)")
    print(list(range(5)), list(range(2, 10, 3)), list(range(3, 0, -1)))

    print("--- enumerate gives the index, zip walks two lists together")
    names, scores = ["a", "b", "c"], [0.9, 0.4, 0.7]
    for position, name in enumerate(names, start=1):
        print(position, name)
    for name, value in zip(names, scores, strict=True):
        print(name, value)

    print("--- while with break: the shape of an agent loop")
    steps = 0
    while True:
        steps += 1
        if steps == 3:                      # always have a way to stop
            break
    print("stopped after", steps)

    print("--- for / else: 'searched everything, found nothing'")
    for value in scores:
        if value > 0.95:
            print("found")
            break
    else:
        print("nothing above 0.95")         # this one runs

    print("--- match looks at the SHAPE of data")
    replies = [
        {"type": "text", "text": "hello"},
        {"type": "tool", "name": "search", "args": {"q": "python"}},
        {"type": "???"},
    ]
    for reply in replies:
        match reply:
            case {"type": "text", "text": body}:
                print("say:", body)
            case {"type": "tool", "name": tool, "args": args}:
                print("call:", tool, args)
            case _:
                print("unknown reply")


# ---------------------------------------------------------------- EXERCISES


def fizzbuzz(n):
    """List for 1..n: "Fizz" for multiples of 3, "Buzz" for 5, "FizzBuzz" for
    both, otherwise the number itself.
    """
    raise NotImplementedError


def first_error(status_codes):
    """Index of the first code that is 400 or more, or -1 if there is none."""
    raise NotImplementedError


def backoff_delays(attempts, base, cap):
    """Wait times for retries: base, base*2, base*4 ... never above cap.
    backoff_delays(5, 1, 10) -> [1, 2, 4, 8, 10]
    """
    raise NotImplementedError


def messages_that_fit(token_counts, limit):
    """How many messages, taken in order, fit inside limit tokens?
    Stop at the first one that does not fit. ([50, 30, 40, 5], 100) -> 2
    """
    raise NotImplementedError


def route(message):
    """Use match.
    {"role": "user", "content": X}   -> "answer: X"
    {"role": "tool", "name": N}      -> "tool: N"
    anything else                    -> "ignore"
    """
    raise NotImplementedError


CHECKS = [
    ("fizzbuzz(5)", lambda: fizzbuzz(5), [1, 2, "Fizz", 4, "Buzz"]),
    ("fizzbuzz(15) ends with FizzBuzz", lambda: fizzbuzz(15)[-1], "FizzBuzz"),
    ("first_error found", lambda: first_error([200, 201, 429, 500]), 2),
    ("first_error none", lambda: first_error([200, 204]), -1),
    ("backoff_delays", lambda: backoff_delays(5, 1, 10), [1, 2, 4, 8, 10]),
    ("messages_that_fit stops", lambda: messages_that_fit([50, 30, 40, 5], 100), 2),
    ("messages_that_fit exact", lambda: messages_that_fit([50, 50], 100), 2),
    ("route user", lambda: route({"role": "user", "content": "hi"}), "answer: hi"),
    ("route tool", lambda: route({"role": "tool", "name": "search"}), "tool: search"),
    ("route other", lambda: route({"role": "system"}), "ignore"),
]

# INTERVIEW
#   Q1. When does the else of a for loop run?
#   Q2. Why does removing items from a list while looping over it go wrong?
#   Q3. How is match different from a JavaScript switch?
#
# MY NOTES:
#

if __name__ == "__main__":
    lesson()
