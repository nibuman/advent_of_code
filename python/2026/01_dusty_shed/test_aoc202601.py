"""Tests for AoC 1, 2026: Dusty Shed."""

# Third party imports
import pytest

import aoc202601


@pytest.fixture
def example1():
    puzzle_input = aoc202601.read_file("example1.txt")
    return aoc202601.parse(puzzle_input)


@pytest.fixture
def real_data():
    puzzle_input = aoc202601.read_file("input.txt")
    return aoc202601.parse(puzzle_input)


def test_part1_example1(example1):
    """Test part 1 on example input."""
    assert aoc202601.part1(example1) == 186276


def test_part2_example1(example1):
    """Test part 2 on example input."""
    assert aoc202601.part2(example1) == 193050


def test_part1_real(real_data):
    """Test part 1 on real input."""
    assert aoc202601.part1(real_data) == 41573070


def test_part2_real(real_data):
    """Test part 2 on real input."""
    assert aoc202601.part2(real_data) == 171338496
