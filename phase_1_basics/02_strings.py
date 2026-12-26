"""
02 - STRINGS AND F-STRINGS                                (tracker: Python row 1)

WHY FOR AI: prompts, documents and model replies are strings. Cleaning text,
building prompts and cutting text to size is daily work.

COMING FROM JAVASCRIPT
    `Hi ${name}`              f"Hi {name}"
    s.length                  len(s)
    s.slice(1, 4)             s[1:4]
    s.at(-1)                  s[-1]
    s.trim()                  s.strip()
    arr.join(", ")            ", ".join(arr)    (join belongs to the STRING)
    s.includes("x")           "x" in s
    s.toUpperCase()           s.upper()

TRAPS
    1. Strings never change. s.upper() returns a NEW string; s stays the same.
    2. split() with no argument splits on any run of whitespace. split(" ") does not.
    3. ", ".join([1, 2]) fails: every item must already be a string.
    4. strip("abc") removes any of those CHARACTERS, not the word "abc".
       Use removeprefix / removesuffix for whole words.
    5. len(text) counts characters, not tokens and not bytes.
"""


def lesson():
    text = "Large Language Model"

    print("--- index and slice: [start:stop:step], stop is NOT included")
    print(text[0], text[-1])                # L l
    print(text[0:5])                        # Large
    print(text[-5:])                        # Model
    print(text[::-1])                       # ledoM egaugnaL egraL
    print(text[0:999])                      # a slice past the end is fine

    print("--- strings are immutable")
    text.upper()                            # result thrown away
    print(text)                             # Large Language Model

    print("--- split and join")
    messy = "  too   many\n spaces "
    print(messy.split())                    # ['too', 'many', 'spaces']
    print(messy.split(" "))                 # full of empty strings
    print(" ".join(messy.split()))          # too many spaces

    print("--- f-string formatting")
    name, tokens, cost = "small-model", 1234567, 0.01234
    print(f"{tokens:,}")                    # 1,234,567
    print(f"{cost:.2f}")                    # 0.01
    print(f"{0.876:.1%}")                   # 87.6%
    print(f"[{name:<15}] [{name:>15}]")     # pad right, pad left
    print(f"{tokens=}")                     # tokens=1234567   quick debugging
    print(f'{{"json": "{name}"}}')          # {{ }} prints real braces

    print("--- multi-line strings are how prompts are written")
    prompt = (
        "You are a helpful assistant.\n"
        f"Answer using at most {50} words.\n"
    )
    print(prompt)

    print("--- strip versus removeprefix")
    print("data: add".strip("data: "))      # empty: every character was stripped
    print("data: add".removeprefix("data: "))   # add

    print("--- characters versus bytes")
    print(len("cafe\u0301"), len("cafe\u0301".encode("utf-8")))   # 5 6


# ---------------------------------------------------------------- EXERCISES


def clean_text(text):
    """Lowercase, and turn every run of whitespace into one space.
    "  Hello\\n  WORLD " -> "hello world"
    """
    raise NotImplementedError


def mask_key(key):
    """Hide an API key for logs: first 3 + "..." + last 4.
    "sk-abcdef1234" -> "sk-...1234". If it has fewer than 12 characters: "***".
    """
    raise NotImplementedError


def truncate(text, limit):
    """Return text unchanged if it fits in limit characters. Otherwise cut it so
    the result INCLUDING a final "..." is exactly limit long.
    truncate("abcdefghij", 8) -> "abcde..."
    """
    raise NotImplementedError


def usage_line(model, tokens, cost):
    """One log line: model padded to 10, tokens with commas, cost to 4 decimals.
    ("mini", 12500, 0.03) -> "mini      | 12,500 tokens | $0.0300"
    """
    raise NotImplementedError


def build_prompt(question, documents):
    """Build this exact text (no newline at the end):

    Context:
    [1] first doc
    [2] second doc

    Question: the question

    Hint: enumerate(documents, start=1), then "\\n".join(...)
    """
    raise NotImplementedError


CHECKS = [
    ("clean_text", lambda: clean_text("  Hello\n  WORLD "), "hello world"),
    ("mask_key long", lambda: mask_key("sk-abcdef1234"), "sk-...1234"),
    ("mask_key short", lambda: mask_key("sk-12"), "***"),
    ("truncate fits", lambda: truncate("abc", 3), "abc"),
    ("truncate cuts", lambda: truncate("abcdefghij", 8), "abcde..."),
    ("usage_line", lambda: usage_line("mini", 12500, 0.03),
     "mini      | 12,500 tokens | $0.0300"),
    ("build_prompt", lambda: build_prompt("Why?", ["Doc A", "Doc B"]),
     "Context:\n[1] Doc A\n[2] Doc B\n\nQuestion: Why?"),
]

# INTERVIEW
#   Q1. Why are Python strings immutable, and what does that cost you in a loop?
#   Q2. Why is "".join(parts) better than adding strings with += in a loop?
#   Q3. What is the difference between str and bytes?
#
# MY NOTES:
#

if __name__ == "__main__":
    lesson()
