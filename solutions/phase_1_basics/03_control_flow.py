"""Solutions for 03. Try each exercise for 15-20 minutes before looking."""


def fizzbuzz(n):
    result = []
    for i in range(1, n + 1):
        if i % 15 == 0:                 # check "both" first
            result.append("FizzBuzz")
        elif i % 3 == 0:
            result.append("Fizz")
        elif i % 5 == 0:
            result.append("Buzz")
        else:
            result.append(i)
    return result


def first_error(status_codes):
    for index, code in enumerate(status_codes):
        if code >= 400:
            return index
    return -1


def backoff_delays(attempts, base, cap):
    delays = []
    for attempt in range(attempts):
        delays.append(min(base * 2 ** attempt, cap))
    return delays


def messages_that_fit(token_counts, limit):
    used = 0
    count = 0
    for tokens in token_counts:
        if used + tokens > limit:
            break
        used += tokens
        count += 1
    return count


def route(message):
    match message:
        case {"role": "user", "content": text}:
            return f"answer: {text}"
        case {"role": "tool", "name": name}:
            return f"tool: {name}"
        case _:
            return "ignore"


# Q1. Only when the loop finished without hitting break.
# Q2. The remaining items shift left while the loop position moves right, so the
#     item after each removed one is skipped.
# Q3. match checks the structure of a value and pulls parts out into variables.
#     There is no fall-through, so no break is needed.
