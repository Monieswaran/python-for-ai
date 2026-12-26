"""Solutions for 08. Try each exercise for 15-20 minutes before looking."""


def user_texts(messages):
    return [m["content"].strip() for m in messages if m["role"] == "user"]


def parse_scores(lines):
    return {name: float(value) for name, value in (line.split(":") for line in lines)}


def flatten(batches):
    return [item for batch in batches for item in batch]


def total_characters(documents):
    return sum(len(document) for document in documents)


def label_scores(scores):
    return ["keep" if score >= 0.5 else "drop" for score in scores]


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


# Q1. List: you need it more than once, or need len() or an index. Generator: you go
#     through it once, or the data is too big for memory.
# Q2. The second loop gets nothing, and there is no error. That is why it is hard to spot.
# Q3. with open(path) as f: total = sum(len(line) for line in f)
#     The file is read line by line, so memory use stays small.
