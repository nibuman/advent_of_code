"""AoC 3, 2026: Foggy Forest."""

# Standard library imports
import pathlib
import sys
from datetime import datetime


def parse(puzzle_input: str) -> list[str]:
    """Parse input."""
    data = puzzle_input.split("\n")
    return data


def is_grid(grid, r1, c1, c2, r2=None) -> bool:
    length = c2 - c1
    depth = 0 if r2 is None else r2 - r1
    positions = [(r1 + length, c1 - depth), (r1 + length + depth, c1 + length - depth)]
    try:
        result = all(grid[r][c] == "#" and r >= 0 and c >= 0 for r, c in positions)
    except IndexError:
        return False
    return result


def part1(grid):
    """Solve part 1."""
    squares = 0
    for r, row in enumerate(grid[:-1]):
        for c, char in enumerate(row[:-1]):
            if char == "#":
                for next_c, next_char in enumerate(row[c + 1 :], start=c + 1):
                    if next_char == "#" and is_grid(grid, r, c, next_c):
                        squares += 1
    return squares


def part2(grid):
    """Solve part 2."""
    squares = 0
    for r1, row1 in enumerate(grid[:-1]):
        for c1, char in enumerate(row1[:-1]):
            if char == "#":
                for r2, row2 in enumerate(grid[r1:], start=r1):
                    for c2, next_char in enumerate(row2[c1 + 1 :], start=c1 + 1):
                        if next_char == "#" and is_grid(grid, r1, c1, c2, r2):
                            squares += 1
    return squares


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
