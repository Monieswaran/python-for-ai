"""Run a topic, check your exercises, and see your progress.

    python run.py                 progress for every topic
    python run.py 1               topic 01: lesson output, then your exercises
    python run.py 1 --check       topic 01: exercises only
    python run.py 1 --solution    run the checks against the solution file
    python run.py --verify        run the checks against every solution file
"""

import argparse
import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).parent


def load(path):
    """Import a file by path (needed because the names start with a digit)."""
    spec = importlib.util.spec_from_file_location(f"topic_{path.stem}", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def topic_files():
    return sorted(ROOT.glob("phase_*/[0-9][0-9]_*.py"))


def use_solutions(topic, path):
    """Replace the exercise functions with the ones from the solution file."""
    solution = load(ROOT / "solutions" / path.parent.name / path.name)
    for name, value in vars(solution).items():
        if callable(value) and not name.startswith("_"):
            setattr(topic, name, value)


def run_checks(topic, verbose=True):
    """Return (passed, total). Each check is (label, function, expected)."""
    passed = 0
    for label, call, expected in topic.CHECKS:
        try:
            got = call()
        except NotImplementedError:
            status, detail = "TODO", ""
        except Exception as error:
            status, detail = "FAIL", f"raised {type(error).__name__}: {error}"
        else:
            # The type check stops 1 == True and 1 == 1.0 from passing.
            if got == expected and type(got) is type(expected):
                status, detail = "PASS", ""
                passed += 1
            else:
                status = "FAIL"
                detail = f"expected {expected!r}\n         got      {got!r}"
        if verbose:
            print(f"  [{status}] {label}")
            if detail:
                print(f"         {detail}")
    return passed, len(topic.CHECKS)


def show_progress(solutions=False):
    done = total = 0
    phase = None
    for path in topic_files():
        if path.parent.name != phase:
            phase = path.parent.name
            print(f"\n{phase}")
        try:
            topic = load(path)
            if solutions:
                use_solutions(topic, path)
            passed, count = run_checks(topic, verbose=False)
        except Exception as error:
            print(f"  {path.stem:<34} cannot load: {type(error).__name__}: {error}")
            total += 1
            continue
        bar = "#" * round(10 * passed / count)
        print(f"  {path.stem:<34} [{bar:<10}] {passed}/{count}")
        done += passed
        total += count
    print(f"\nTotal: {done}/{total} checks passing")
    return done == total


def main():
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("topic", nargs="?", type=int, help="topic number, e.g. 1")
    parser.add_argument("--check", action="store_true", help="skip the lesson")
    parser.add_argument("--solution", action="store_true", help="check the solution file")
    parser.add_argument("--verify", action="store_true", help="check all solution files")
    args = parser.parse_args()

    if args.topic is None:
        ok = show_progress(solutions=args.verify)
        sys.exit(0 if ok or not args.verify else 1)

    matches = [p for p in topic_files() if p.name.startswith(f"{args.topic:02d}_")]
    if not matches:
        sys.exit(f"No topic {args.topic:02d} yet. Run 'python run.py' to see the list.")
    path = matches[0]
    topic = load(path)
    if args.solution:
        use_solutions(topic, path)
    elif not args.check:
        topic.lesson()

    print(f"\n===== EXERCISES: {path.stem} =====")
    passed, count = run_checks(topic)
    print(f"\n{passed}/{count} passing")


if __name__ == "__main__":
    main()
