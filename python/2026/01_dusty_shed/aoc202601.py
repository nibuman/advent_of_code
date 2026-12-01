"""AoC 1, 2026: Dusty Shed."""

# Standard library imports
import pathlib
import sys
from collections import Counter
from datetime import datetime


def parse(puzzle_input: str) -> list[str]:
    """Parse input."""
    data = puzzle_input.split("\n")
    return data


def part1(data):
    """Solve part 1."""
    top_3 = Counter(data).most_common(3)
    product = 1
    for n, _ in top_3:
        product *= int(n)
    return product


def part2(data):
    """Solve part 2."""
    bottom_3 = sorted(Counter(data).items(), key=lambda x: x[1])[:3]
    product = 1
    for n, _ in bottom_3:
        product *= int(n)
    return product


def solve(puzzle_input):
    """Solve the puzzle for the given input."""
    data = parse(puzzle_input)
    for name, func in (("Part1", part1), ("Part2", part2)):
        t1 = datetime.now()
        result = func(data)
        t2 = datetime.now()
        yield name, result, (t2 - t1).microseconds


def read_file(file_name) -> str:
    PUZZLE_DIR = pathlib.Path(__file__).parent
    return pathlib.Path(PUZZLE_DIR / file_name).read_text().rstrip()


if __name__ == "__main__":
    DEFAULT_INPUT_FILES = ["example1.txt", "input.txt"]
    puzzle_input_files = sys.argv[1:] or DEFAULT_INPUT_FILES
    for file_name in puzzle_input_files:
        print(f"\n{file_name}:")
        solutions = solve(puzzle_input=read_file(file_name))
        print(
            "\n".join(f"{puzzle}: {solution} (in {time / 1000} ms)" for puzzle, solution, time in solutions)
        )
