"""Solutions for 02. Try each exercise for 15-20 minutes before looking."""


def clean_text(text):
    return " ".join(text.lower().split())


def mask_key(key):
    if len(key) < 12:
        return "***"
    return f"{key[:3]}...{key[-4:]}"


def truncate(text, limit):
    if len(text) <= limit:
        return text
    return text[: limit - 3] + "..."


def usage_line(model, tokens, cost):
    return f"{model:<10}| {tokens:,} tokens | ${cost:.4f}"


def build_prompt(question, documents):
    context = "\n".join(f"[{n}] {doc}" for n, doc in enumerate(documents, start=1))
    return f"Context:\n{context}\n\nQuestion: {question}"


# Q1. Immutable strings can be dict keys and are safe to share. The cost: every
#     "change" makes a new string, so += in a loop may copy the text again and again.
# Q2. join works out the final size once and copies each part once.
# Q3. str is text (characters). bytes is raw data (0-255). encode() goes from str to
#     bytes, decode() goes back. Files and networks carry bytes.
