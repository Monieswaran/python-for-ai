# Python for AI

Learning Python from the basics up to AI engineering, one topic per file.
Every file has a short lesson, the traps, exercises with automatic checks, and interview questions.

The full topic list is in [ROADMAP.md](ROADMAP.md).

## Start

You need Python 3.12 or newer. Phase 1 needs no other packages.

```bash
git clone https://github.com/Monieswaran/python-for-ai
cd python-for-ai
python run.py 1
```

On Windows, use `py` if `python` is not found.

## How to study one topic

1. Open the file, for example `phase_1_basics/01_variables_and_types.py`, and read the top part.
2. Run `python run.py 1`. Match each printed line with the code that made it. Change something and run it again.
3. Write the exercises: replace each `raise NotImplementedError` with your code.
4. Run `python run.py 1 --check` until every line says PASS.
5. Say the interview answers out loud, then compare with the file in `solutions/`.
6. Write what surprised you under `MY NOTES`, then commit: `git commit -am "Finish 01 variables and types"`.

Try each exercise for 15 to 20 minutes before opening its solution. Write the exercise code without AI help: that is the part that builds the skill.

## Commands

| Command | What it does |
|---|---|
| `python run.py` | Progress for all topics |
| `python run.py 3` | Lesson 03, then its exercises |
| `python run.py 3 --check` | Exercises only |
| `python run.py 3 --solution` | Run the checks against the solution |
| `python run.py --verify` | Run the checks against all solutions |
