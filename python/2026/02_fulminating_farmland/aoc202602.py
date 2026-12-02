"""AoC 2, 2026: Fulminating Farmland."""

# Standard library imports
import pathlib
import sys
from datetime import datetime

SEQUENCE = "roygbv"


def parse(puzzle_input: str) -> str:
    """Parse input."""
    data = puzzle_input.split("\n")
    return data[0]


def distance(from_char: str, to_char: str) -> int:
    from_idx = SEQUENCE.find(from_char)
    to_idx = SEQUENCE.find(to_char)
    dist = (to_idx - from_idx) % 6
    return dist if dist else 6


def part1(data):
    """Solve part 1."""
    from_program = f"r{data}"[:-1]
    return sum(distance(f, t) for f, t in zip(from_program, data))


def part2(data):
    """Solve part 2."""
    ordered_data = "".join(sorted(data, reverse=True, key=lambda x: distance("r", x)))
    return part1(ordered_data)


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
    DEFAULT_INPUT_FILES = ["input.txt"]
    puzzle_input_files = sys.argv[1:] or DEFAULT_INPUT_FILES
    for file_name in puzzle_input_files:
        print(f"\n{file_name}:")
        solutions = solve(puzzle_input=read_file(file_name))
        print(
            "\n".join(f"{puzzle}: {solution} (in {time / 1000} ms)" for puzzle, solution, time in solutions)
        )
