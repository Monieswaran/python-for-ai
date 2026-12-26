"""Solutions for 10. Try each function for 20-30 minutes before looking."""

STOP_WORDS = {"a", "an", "and", "in", "is", "it", "of", "on", "the", "to", "what", "are"}


def tokenize(text):
    words = (word.strip(".,!?;:()\"'") for word in text.lower().split())
    return [word for word in words if word]


def top_words(text, n):
    counts = {}
    for word in tokenize(text):
        if word not in STOP_WORDS:
            counts[word] = counts.get(word, 0) + 1
    return sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))[:n]


def chunk_words(words, size, overlap):
    if not 0 <= overlap < size:
        raise ValueError("overlap must be from 0 to size - 1")
    chunks = []
    start = 0
    while start < len(words):
        chunks.append(words[start:start + size])
        if start + size >= len(words):  # reached the end: no extra tail chunk
            break
        start += size - overlap
    return chunks


def score(question, chunk):
    wanted = set(tokenize(question)) - STOP_WORDS
    return len(wanted & set(chunk))


def search(question, chunks, k):
    scored = [(index, score(question, chunk)) for index, chunk in enumerate(chunks)]
    hits = [pair for pair in scored if pair[1] > 0]
    return sorted(hits, key=lambda pair: (-pair[1], pair[0]))[:k]


# Q1. Models have limited context, and search works better on small focused pieces.
#     Overlap keeps a sentence that crosses a border whole in at least one chunk
#     (as long as the sentence is not longer than the overlap).
# Q2. Meaning. "car" does not match "automobile", and "tuple" does not match "tuples".
# Q3. Too big: more tokens to pay for, and the answer is buried in noise. Too small:
#     the chunk loses the context needed to understand it.
