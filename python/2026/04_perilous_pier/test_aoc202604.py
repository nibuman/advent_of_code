"""Tests for AoC 4, 2026: Perilous Pier."""

# Third party imports
import aoc202604
import pytest


@pytest.fixture
def example1():
    puzzle_input = aoc202604.read_file("example1.txt")
    return aoc202604.parse(puzzle_input)


@pytest.fixture
def example2():
    puzzle_input = aoc202604.read_file("example2.txt")
    return aoc202604.parse(puzzle_input)


@pytest.fixture
def real_data():
    puzzle_input = aoc202604.read_file("input.txt")
    return aoc202604.parse(puzzle_input)


@pytest.mark.skip(reason="Not implemented")
def test_parse_example1(example1):
    """Test that input is parsed properly."""
    assert example1 == ...


@pytest.mark.parametrize(["idx", "expected_result"], enumerate([3, 2, 5, 4, 1, 1]))
def test_count_min_colours(example1, idx, expected_result):
    assert aoc202604.count_min_colours(example1[idx]) == expected_result


def test_part1_example1(example1):
    """Test part 1 on example input."""
    assert aoc202604.part1(example1) == 16


def test_part2_example2(example2):
    """Test part 2 on example input."""
    assert aoc202604.part2(example2) == 16


def test_part1_real(real_data):
    """Test part 1 on real input."""
    assert aoc202604.part1(real_data) == 8046


def test_part2_real(real_data):
    """Test part 2 on real input."""
    assert aoc202604.part2(real_data) == 1855
