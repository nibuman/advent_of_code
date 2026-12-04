"""Tests for AoC 3, 2026: Foggy Forest."""

# Third party imports
import aoc202603
import pytest


@pytest.fixture
def example1():
    puzzle_input = aoc202603.read_file("example1.txt")
    return aoc202603.parse(puzzle_input)


@pytest.fixture
def real_data():
    puzzle_input = aoc202603.read_file("input.txt")
    return aoc202603.parse(puzzle_input)


@pytest.mark.skip(reason="Not implemented")
def test_parse_example1(example1):
    """Test that input is parsed properly."""
    assert example1 == ...


@pytest.mark.parametrize(
    ["grid", "expected_result"],
    [
        ("#...#\n.....\n.....\n.....\n#...#", 1),
        ("#.###\n.##.#\n##.##\n.#.#.\n.##.#", 1),
        (".##..\n.##.#\n.....\n#.##.\n..##.", 2),
        ("#####\n#####\n#####\n#####\n#####", 30),
    ],
)
def test_part1_example1(grid, expected_result):
    """Test part 1 on example input."""
    grid = grid.split("\n")
    assert aoc202603.part1(grid) == expected_result


@pytest.mark.parametrize(
    ["grid", "expected_result"],
    [
        ("#...#\n.....\n.....\n.....\n#...#", 1),
        (".#...\n....#\n.....\n#....\n...#.", 1),
        ("..#....\n....#..\n.#....#\n...#...\n#....#.\n..#....\n....#..", 6),
        ("#.###\n.##.#\n##.##\n.#.#.\n.##.#", 5),
        ("#######\n#######\n#######\n#######\n#######\n#######\n#######", 196),
    ],
)
def test_part2_example1(grid, expected_result):
    """Test part 2 on example input."""
    grid = grid.split("\n")
    assert aoc202603.part2(grid) == expected_result


def test_part1_real(real_data):
    """Test part 1 on real input."""
    assert aoc202603.part1(real_data) == 316


def test_part2_real(real_data):
    """Test part 2 on real input."""
    assert aoc202603.part2(real_data) == 1273
