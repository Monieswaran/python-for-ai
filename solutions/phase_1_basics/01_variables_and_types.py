"""Solutions for 01. Try each exercise for 15-20 minutes before looking."""


def type_name(value):
    return type(value).__name__


def batches_needed(total, size):
    return divmod(total, size)


def request_cost(tokens, price_per_million):
    return round(tokens / 1_000_000 * price_per_million, 6)


def is_blank(text):
    # `text is None or ...` stops before .strip() when text is None.
    return text is None or text.strip() == ""


def choose_temperature(value):
    # `value or 0.7` would wrongly replace 0.
    return 0.7 if value is None else value


# Q1. == asks "same value?", is asks "same object in memory?". Use is for None.
# Q2. None, False, 0, 0.0, "", and empty containers: [], (), {}, set().
# Q3. Dynamic: names have no fixed type, objects do, and types are checked while
#     running. Strong: "1" + 1 is an error instead of a silent conversion.
