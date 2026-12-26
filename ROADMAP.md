# Roadmap

Eight phases, from the first variable to a working agent. Finish a phase, review it, then start the next.
Phase 1 is ready. Files for later phases are added when the phase before is done.

**Priority:** `must` = asked in interviews or used every day. `good` = learn it once. `later` = only when a project needs it.
**Row** = row in the Python tab of the study tracker. "new" = not in the tracker; added after the research below.

## Phase 1: Basics

| # | Topic | Priority | Row |
|---|---|---|---|
| 01 | Variables, types, truthiness, None | must | 1 |
| 02 | Strings and f-strings | must | 1 |
| 03 | if, for, while, match | must | 1 |
| 04 | Lists and tuples | must | 3 |
| 05 | Dictionaries | must | 3 |
| 06 | Sets | must | 3 |
| 07 | Mutability, references, shallow and deep copy | must | 2 |
| 08 | Comprehensions and generator expressions | must | 4 |
| 09 | Choosing the right structure (Big-O) | must | 3 |
| 10 | Mini project: tiny document search | must | 1-4 |

Read alongside: [Python tutorial, chapters 3 to 5](https://docs.python.org/3/tutorial/index.html)

## Phase 2: Functions

| # | Topic | Priority | Row |
|---|---|---|---|
| 11 | Parameters, defaults, `*args`, `**kwargs`, keyword-only | must | 5 |
| 12 | Scope: LEGB, `global`, `nonlocal` | good | 6 |
| 13 | Functions as values, `lambda`, `key=` | must | 7 |
| 14 | Closures | must | 7 |
| 15 | Decorators and `functools.wraps` | must | 7 |
| 16 | Iterators and `yield` | must | 8 |
| 17 | Generator pipelines for big files and streamed replies | must | 8 |
| 18 | Mini project: timing, retry and cache decorators | must | 7 |

## Phase 3: Classes and types

| # | Topic | Priority | Row |
|---|---|---|---|
| 19 | Classes, `self`, class versus instance attributes | must | 9 |
| 20 | Dunder methods and properties | must | 9 |
| 21 | Inheritance versus composition, ABC, Protocol | must | new |
| 22 | Dataclasses and Enum | must | 10 |
| 23 | Type hints, `X \| None`, generics, type checker | must | 10 |
| 24 | Pydantic models, validators, JSON Schema | must | 11 |
| 25 | Mini project: validate messy model output | must | 11 |

Read alongside: [Python tutorial, chapter 9](https://docs.python.org/3/tutorial/classes.html)

## Phase 4: Writing real programs

| # | Topic | Priority | Row |
|---|---|---|---|
| 26 | Exceptions and custom errors | must | 12 |
| 27 | Context managers and `with` | must | 12 |
| 28 | Modules, packages, imports, project layout | must | 13 |
| 29 | Environments: venv, pip, uv, `pyproject.toml` | must | 14 |
| 30 | Files: pathlib, text, JSON, JSONL, CSV | must | 15 |
| 31 | Standard library: collections, itertools, functools | must | 16 |
| 32 | Logging, settings and secrets (`.env`) | must | new |
| 33 | Regular expressions and dates | good | new |
| 34 | Memory: reference counting, garbage collection | good | 21 |
| 35 | Mini project: command-line document loader | must | 15 |

Read alongside: [Python tutorial, chapters 6 to 12](https://docs.python.org/3/tutorial/index.html)

## Phase 5: Async and concurrency

Model calls spend most of their time waiting, so this phase matters most for AI work.

| # | Topic | Priority | Row |
|---|---|---|---|
| 36 | `async` / `await` and the event loop (compared with Node.js) | must | 17 |
| 37 | `gather`, `TaskGroup`, timeouts, cancelling | must | 17 |
| 38 | Semaphores, queues, rate limits | must | 17 |
| 39 | Async generators for streaming | must | 17 |
| 40 | The GIL: threads, processes or async? | must | 18 |
| 41 | Mini project: run 100 fake model calls, 5 at a time | must | 17 |

Read alongside: [asyncio tasks](https://docs.python.org/3/library/asyncio-task.html)

## Phase 6: APIs and testing

| # | Topic | Priority | Row |
|---|---|---|---|
| 42 | HTTP with httpx: timeouts, errors, retries | must | 19 |
| 43 | Reading a streamed reply (server-sent events) | must | 19 |
| 44 | pytest: fixtures, parametrize | must | 20 |
| 45 | Mocking: testing model code without a model | must | 20 |
| 46 | FastAPI: routes, Pydantic models, dependencies | must | FastAPI tab |
| 47 | FastAPI: streaming and background work | must | FastAPI tab |
| 48 | SQL from Python, safely | must | new |
| 49 | Docker for a Python app | good | new |

Read alongside: [FastAPI tutorial](https://fastapi.tiangolo.com/tutorial/)

## Phase 7: Data

| # | Topic | Priority | Row |
|---|---|---|---|
| 50 | NumPy arrays, vectorising, broadcasting | must | new |
| 51 | Cosine similarity and top-k search | must | new |
| 52 | pandas: load, clean, group, compare results | good | new |
| 53 | Reading text from PDFs | good | new |

Read alongside: [NumPy for absolute beginners](https://numpy.org/doc/stable/user/absolute_beginners.html)

## Phase 8: AI engineering in Python

Uses a local model through Ollama, so there is nothing to pay.

| # | Topic | Priority | Row (AI Engineering tab) |
|---|---|---|---|
| 54 | Call a model: messages, tokens, temperature, streaming | must | 1, 4 |
| 55 | Structured output with Pydantic | must | 5 |
| 56 | Tool calling | must | 6 |
| 57 | Embeddings and a vector store | must | 7, 8 |
| 58 | RAG from scratch, with citations | must | 9, 24 |
| 59 | An agent loop from scratch | must | 11 |
| 60 | An MCP server in Python | good | 13-16 |
| 61 | Evals: measuring answer quality | must | 18 |

## Not now

PyTorch, TensorFlow, model training, heavy maths, metaclasses, and learning several agent frameworks at once.
They belong to ML engineering or can wait until a job or project asks for them.

## After this

DSA practice in Python, then study books, each as its own track.

## Where the topic list comes from

Checked on 26 December 2026.

- **Study tracker:** all 21 rows of the Python tab are covered.
- **Indian job market:** Python was the most requested skill on [FetchJobs](https://fetchjobs.in), in 36.5% of 5,629 active tech postings from the last 30 days.
- **AI engineer postings:** Python in [71% of 834](https://www.onetworesume.com/skills/ai-engineer) and [63%](https://axialsearch.com/insights/ai-engineering-careers) of the postings two studies looked at.
- **Interview question lists:** [Cloudsoft, 60 questions](https://cloudsoftsol.com/blog/python-for-ai-interview-questions/) and [Build Fast with AI, 28 questions](https://www.buildfastwithai.com/ai-interview-prep/python-for-ai). Both are training companies, so they were used for topics, not as proof of what every company asks.
- **Learning order:** [AWS Builder roadmap](https://builder.aws.com/content/3Jwcb5fEIWJpfkaHQtkWevzU4Et/python-for-ai-engineering-the-complete-roadmap-from-fundamentals-to-llms-agents-mlops-and-production-ai) and [Python for AI engineers: what to skip](https://cloudsoftsol.com/blog/python-for-ai-engineers/).
