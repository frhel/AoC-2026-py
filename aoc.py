"""Pretty console output and timing for Advent of Code days. Stdlib only.

A day file looks like:

    import aoc

    def parse(text): ...
    def part1(data): ...
    def part2(data): ...

    EX1 = EX2 = None

    if __name__ == "__main__":
        aoc.main(parse, part1, part2, ex1=EX1, ex2=EX2)

`main` prints the day plate, checks the example answers (skipped while EX1/EX2
are None), then runs both parts on inputs/dayNN/in.txt and times each one.
Parsing gets its own line, so part 1 and part 2 are solve time only. Total is
wall time from the start of main: it also covers the example check and reading
the input, so it sits a little above the sum of the rows.
Both parts get the same parsed `data`, so part 2 can reuse anything part 1
left behind. Pass `-e` (or `--example`) to print both parts' answers on
inputs/dayNN/ex.txt instead, which is how EX1/EX2 get filled in:

    ./run 2 -e
"""

import sys
import time
from pathlib import Path

_WIDTH = 50
_RESET = "\033[0m"
_BOLD = "\033[1m"
_COLORS = {
    "blue": "\033[34m",
    "white": "\033[37m",
    "yellow": "\033[33m",
    "green": "\033[32m",
    "red": "\033[31m",
}
_TTY = sys.stdout.isatty()


def _paint(text, color):
    return f"{_BOLD}{_COLORS[color]}{text}{_RESET}" if _TTY else str(text)


def _row(plain, painted):
    """Print a painted row padded with dashes to a fixed visual width."""
    pad = _WIDTH - len(plain) - 1
    print(painted + (_paint(" " + "-" * pad, "white") if pad > 0 else ""))


def _unit(seconds):
    """Pick a readable unit for a duration given in seconds."""
    if seconds < 1e-3:
        return seconds * 1e6, "µs"
    if seconds < 1:
        return seconds * 1e3, "ms"
    if seconds < 60:
        return seconds, "s"
    if seconds < 3600:
        return seconds / 60, "m"
    return seconds / 3600, "h"


def plate(day):
    """Print the `-= DAY 07 =-` banner."""
    title = f"-= DAY {day} =-"
    left = (_WIDTH - len(title) - 2) // 2
    right = _WIDTH - len(title) - 2 - left
    print()
    print(
        _paint("-" * left, "blue"), _paint(title, "white"), _paint("-" * right, "blue")
    )


def _duration(seconds):
    """Return the plain and painted `[- t unit -]` segment."""
    t, unit = _unit(seconds)
    plain = f"[- {t:.4f} {unit} -]"
    painted = (
        _paint("[- ", "white")
        + _paint(f"{t:.4f}", "green")
        + " "
        + _paint(unit, "red")
        + _paint(" -]", "white")
    )
    return plain, painted


def parse_time(seconds):
    """Print `Parse [- t unit -]`."""
    plain, painted = _duration(seconds)
    _row(f"--- Parse {plain}", _paint("--- Parse", "white") + " " + painted)


def answer(part, value, seconds):
    """Print `Part N [- answer -] in [- t unit -]`."""
    value = str(value)
    plain, painted = _duration(seconds)
    _row(
        f"--- Part {part} [- {value} -] in {plain}",
        _paint(f"--- Part {part} [- ", "white")
        + _paint(value, "yellow")
        + _paint(" -] in ", "white")
        + painted,
    )


def total(seconds):
    """Print the total runtime line."""
    plain, painted = _duration(seconds)
    _row(f"--- Total Time: {plain}", _paint("--- Total Time:", "white") + " " + painted)


def example_ok():
    """Print the `Example [- ok -]` line."""
    plain = "--- Example [- ok -]"
    _row(plain, _paint("--- Example [- ok -]", "green"))


def _fail(label, expected, got):
    print()
    print(
        _paint(f"Example {label} failed: expected {expected}, got {got}", "red"),
        file=sys.stderr,
    )
    sys.exit(1)


def examples(parse, part1, part2, text):
    """Print what each part answers on the example input, so EX1/EX2 can be filled in."""
    data = parse(text)
    for part, solve in ((1, part1), (2, part2)):
        print(f"--- Example part {part} [- {solve(data)} -]", flush=True)


def main(parse, part1, part2, ex1=None, ex2=None):
    """Run one day: example check, then both parts on the real input."""
    start = time.perf_counter()
    script = Path(sys.argv[0]).resolve()
    day = script.stem
    if not (day.startswith("day") and day[3:].isdigit()):
        sys.exit(f"aoc.main called from {script.name}; expected a dayNN.py script")

    inputs = script.parent / "inputs" / day
    plate(day[3:])

    ex_text = (inputs / "ex.txt").read_text() if (inputs / "ex.txt").exists() else ""
    if {"-e", "--example"} & set(sys.argv[1:]):
        if not ex_text.strip():
            sys.exit(f"No example input at {inputs / 'ex.txt'}.")
        examples(parse, part1, part2, ex_text)
        return
    if ex_text.strip() and (ex1 is not None or ex2 is not None):
        if ex1 is not None:
            got = part1(parse(ex_text))
            if str(got) != str(ex1):
                _fail("part 1", ex1, got)
        if ex2 is not None:
            got = part2(parse(ex_text))
            if str(got) != str(ex2):
                _fail("part 2", ex2, got)
        example_ok()

    in_path = inputs / "in.txt"
    if not in_path.exists() or not in_path.read_text().strip():
        sys.exit(
            f"\nNo puzzle input at {in_path}.\nRun ./new {day[3:]} or paste it in."
        )
    t = time.perf_counter()
    data = parse(in_path.read_text())
    parse_time(time.perf_counter() - t)

    t = time.perf_counter()
    a1 = part1(data)
    answer(1, a1, time.perf_counter() - t)

    t = time.perf_counter()
    a2 = part2(data)
    answer(2, a2, time.perf_counter() - t)

    total(time.perf_counter() - start)
    print()
