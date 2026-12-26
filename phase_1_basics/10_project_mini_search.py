"""
10 - MINI PROJECT: A TINY DOCUMENT SEARCH                 (tracker: Python rows 1-4)

You build the skeleton of a RAG app with no libraries: clean text, cut it into
overlapping chunks, score each chunk against a question, return the best ones.
Later phases replace the word matching with embeddings. The shape stays the same.

Overlapping chunking and "top N words" are also common live-coding questions for
AI roles, so practise until you can write them without help.

HOW TO WORK
    Go in order: each function helps the next one. Check after every function.
    Then change the document in lesson() to a text of your own and search it.

WHY OVERLAP? If an answer sits on the border between two chunks, neither chunk
has all of it. Repeating a few words at the border fixes most of those cases.
"""

STOP_WORDS = {"a", "an", "and", "in", "is", "it", "of", "on", "the", "to", "what", "are"}

DOCUMENT = """
Python lists are mutable and keep order. Tuples are immutable, so they can be
dictionary keys. Sets remove duplicates and make lookups fast. Generators create
one item at a time, which saves memory when a file is very large.
"""


def lesson():
    try:
        chunks = chunk_words(tokenize(DOCUMENT), size=12, overlap=3)
        for question in ("What are tuples?", "How to save memory?"):
            print("\nQ:", question)
            for index, points in search(question, chunks, k=1):
                print(f"   chunk {index}, score {points}:", " ".join(chunks[index]))
    except NotImplementedError:
        print("Finish the exercises, then run this again to see your search work.")


# ---------------------------------------------------------------- EXERCISES


def tokenize(text):
    """Lowercase words without punctuation at either end; drop empty results.
    "Hello, World! It's" -> ["hello", "world", "it's"]
    Hint: word.strip(".,!?;:()\\"'")
    """
    raise NotImplementedError


def top_words(text, n):
    """The n most common words as (word, count), ignoring STOP_WORDS.
    Highest count first, ties A to Z.
    """
    raise NotImplementedError


def chunk_words(words, size, overlap):
    """Cut a list of words into chunks of `size`, where each chunk starts with the
    last `overlap` words of the one before. Stop once a chunk reaches the end.

    ([1,2,3,4,5], size=3, overlap=1) -> [[1,2,3], [3,4,5]]

    If overlap is not smaller than size the loop would never end, so begin with:
        if not 0 <= overlap < size:
            raise ValueError("overlap must be from 0 to size - 1")
    """
    raise NotImplementedError


def score(question, chunk):
    """How many DIFFERENT question words (without STOP_WORDS) are in the chunk?
    question is a string, chunk is a list of words.
    """
    raise NotImplementedError


def search(question, chunks, k):
    """The best k chunks as (chunk index, score). Highest score first, ties by
    lower index. Leave out chunks that score 0.
    """
    raise NotImplementedError


def _bad_overlap():
    try:
        chunk_words([1, 2, 3], 2, 2)
    except ValueError:
        return "ValueError"
    return "no error"


_CHUNKS = [["cats", "sleep"], ["dogs", "and", "cats", "play"], ["birds", "fly"]]

CHECKS = [
    ("tokenize", lambda: tokenize("Hello, World! It's -- (ok)."),
     ["hello", "world", "it's", "--", "ok"]),
    ("tokenize drops empty", lambda: tokenize("a ... b"), ["a", "b"]),
    ("top_words", lambda: top_words("The cat and the dog. Dog, bird!", 2),
     [("dog", 2), ("bird", 1)]),
    ("chunk_words", lambda: chunk_words([1, 2, 3, 4, 5], 3, 1), [[1, 2, 3], [3, 4, 5]]),
    ("chunk_words short tail", lambda: chunk_words([1, 2, 3, 4], 3, 1), [[1, 2, 3], [3, 4]]),
    ("chunk_words smaller than size", lambda: chunk_words([1, 2], 5, 1), [[1, 2]]),
    ("chunk_words empty", lambda: chunk_words([], 3, 1), []),
    ("chunk_words bad overlap", _bad_overlap, "ValueError"),
    ("score", lambda: score("What is a cat? Cat dog", ["the", "cat", "is"]), 1),
    ("search", lambda: search("dogs and cats", _CHUNKS, 5), [(1, 2), (0, 1)]),
    ("search k", lambda: search("dogs and cats", _CHUNKS, 1), [(1, 2)]),
]

# INTERVIEW
#   Q1. Why do we split documents into chunks, and why overlap them?
#   Q2. What does this keyword search miss that embeddings would find?
#   Q3. What happens to cost and quality if chunks are too big? Too small?
#
# MY NOTES:
#

if __name__ == "__main__":
    lesson()
