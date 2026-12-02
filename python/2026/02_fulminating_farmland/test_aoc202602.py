"""Tests for AoC 2, 2026: Fulminating Farmland."""

# Third party imports
import aoc202602
import pytest


@pytest.fixture
def example1():
    puzzle_input = aoc202602.read_file("example1.txt")
    return aoc202602.parse(puzzle_input)


@pytest.fixture
def real_data():
    puzzle_input = aoc202602.read_file("input.txt")
    return aoc202602.parse(puzzle_input)


@pytest.mark.parametrize(
    ["from_char", "to_char", "expected_result"],
    [
        ("r", "r", 6),
        ("r", "o", 1),
        ("r", "y", 2),
        ("y", "r", 4),
        ("b", "g", 5),
    ],
)
def test_distance(from_char, to_char, expected_result):
    assert expected_result == aoc202602.distance(from_char, to_char)


@pytest.mark.skip(reason="Not implemented")
def test_parse_example1(example1):
    """Test that input is parsed properly."""
    assert example1 == ...


@pytest.mark.parametrize(
    ["data", "expected_result"],
    [
        ("roygbv", 11),
        ("vbgyor", 30),
        ("vvvvvv", 35),
    ],
)
def test_part1_example1(data, expected_result):
    """Test part 1 on example input."""
    assert aoc202602.part1(data) == expected_result


@pytest.mark.parametrize(
    ["program", "expected_result"],
    [
        ("vrvbvg", 33),
        ("rybryb", 32),
        ("groovyyoyo", 55),
        ("roygbvroygbvroygbv", 103),
    ],
)
def test_part2_example1(program, expected_result):
    """Test part 2 on example input."""
    assert aoc202602.part2(program) == expected_result


def test_part1_real(real_data):
    """Test part 1 on real input."""
    assert aoc202602.part1(real_data) == 3883


def test_part2_real(real_data):
    """Test part 2 on real input."""
    assert aoc202602.part2(real_data) == 6367
