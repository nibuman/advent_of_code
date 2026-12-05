"""AoC 5, 2026: Rhythmic factory."""

# Standard library imports
import pathlib
import sys
from datetime import datetime


def parse(puzzle_input: str) -> list[str]:
    """Parse input."""
    data = puzzle_input.split(" ")
    return [d.removeprefix("[").removesuffix("]") for d in data]


def interpret(display: str, command: str) -> str:
    if command.startswith("*"):
        a = int(command[1:])
        return str(int(display) * a)
    elif command.startswith("/"):
        a = int(command[1:])
        return str(int(display) // a)
    elif command[1:3] == "->":
        a = command[0]
        b = command[3]
        return display.replace(a, b)
    elif command == "oct":
        return oct(int(display)).removeprefix("0o")
    elif command == "bksp" and len(display) == 1:
        return "0"
    elif command == "bksp":
        return display[:-1]
    else:
        return command if display == "0" else f"{display}{command}"


def part1(commands):
    """Solve part 1."""
    numbers: set[int] = {0}
    for _ in range(3):
        current_nums = frozenset(numbers)
        for command in commands:
            for num in current_nums:
                new_num = interpret(str(num), command)
                numbers.add(int(new_num))
                # breakpoint()
    return sum(numbers)


def part2(commands):
    """Solve part 2."""
    numbers: set[int] = {0}
    number_len = 0
    while len(numbers) != number_len:
        current_nums = frozenset(numbers)
        number_len = len(numbers)
        for command in commands:
            for num in current_nums:
                new_num = interpret(str(num), command)
                if len(new_num) > 4:
                    continue
                numbers.add(int(new_num))
    return sum(numbers)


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
