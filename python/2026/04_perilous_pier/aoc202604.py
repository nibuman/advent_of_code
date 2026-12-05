"""AoC 4, 2026: Perilous Pier."""

# Standard library imports
import pathlib
import sys
from datetime import datetime


def parse(puzzle_input: str) -> list[str]:
    """Parse input."""
    data = puzzle_input.split("\n")
    return data


def count_min_colours(barcode: str) -> int:
    for seg_length, _ in enumerate(barcode, start=1):
        for seg_idx, _ in enumerate(barcode[:seg_length]):
            colours = set(barcode[seg_idx::seg_length])
            colours.discard("?")
            if len(colours) > 1:
                break
        else:
            return seg_length
    raise Exception("Shouldn't ever get here - what have you done???")  # noqa: TRY002


def part1(data):
    """Solve part 1."""
    return sum(count_min_colours(barcode) for barcode in data)


def part2(data):
    """Solve part 2."""
    barcode = "".join(data)
    return count_min_colours(barcode)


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
