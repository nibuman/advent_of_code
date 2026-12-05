"""Tests for AoC 5, 2026: Rhythmic factory."""

# Third party imports
import aoc202605
import pytest


@pytest.fixture
def example1():
    puzzle_input = aoc202605.read_file("example1.txt")
    return aoc202605.parse(puzzle_input)


@pytest.fixture
def real_data():
    puzzle_input = aoc202605.read_file("input.txt")
    return aoc202605.parse(puzzle_input)


@pytest.mark.skip(reason="Not implemented")
def test_parse_example1(example1):
    """Test that input is parsed properly."""
    assert example1 == ...


@pytest.mark.parametrize(
    ["display", "op", "expected_result"],
    [
        ("0", "*5", "0"),
        ("2", "*5", "10"),
    ],
)
def test_interpret_mult(display: str, op: str, expected_result: str):
    assert aoc202605.interpret(display, op) == expected_result


@pytest.mark.parametrize(
    ["display", "op", "expected_result"],
    [
        ("118", "/7", "16"),
        ("16", "/7", "2"),
    ],
)
def test_interpret_div(display: str, op: str, expected_result: str):
    assert aoc202605.interpret(display, op) == expected_result


@pytest.mark.parametrize(
    ["display", "op", "expected_result"],
    [
        ("101", "1->8", "808"),
        ("0", "0->8", "8"),
    ],
)
def test_interpret_trans(display: str, op: str, expected_result: str):
    assert aoc202605.interpret(display, op) == expected_result


@pytest.mark.parametrize(
    ["display", "op", "expected_result"],
    [
        ("123", "oct", "173"),
        ("173", "oct", "255"),
    ],
)
def test_interpret_oct(display: str, op: str, expected_result: str):
    assert aoc202605.interpret(display, op) == expected_result


@pytest.mark.parametrize(
    ["display", "op", "expected_result"],
    [
        ("26", "bksp", "2"),
        ("2", "bksp", "0"),
    ],
)
def test_interpret_bksp(display: str, op: str, expected_result: str):
    assert aoc202605.interpret(display, op) == expected_result


@pytest.mark.parametrize(
    ["display", "op", "expected_result"],
    [
        ("0", "3", "3"),
        ("3", "3", "33"),
    ],
)
def test_interpret_append(display: str, op: str, expected_result: str):
    assert aoc202605.interpret(display, op) == expected_result


def test_part1_example1(example1):
    """Test part 1 on example input."""
    assert aoc202605.part1(example1) == 4268


def test_part2_example1(example1):
    """Test part 2 on example input."""
    assert aoc202605.part2(example1) == 35332647


def test_part1_real(real_data):
    """Test part 1 on real input."""
    assert aoc202605.part1(real_data) == 27059


@pytest.mark.skip(reason="Not implemented")
def test_part2_real(real_data):
    """Test part 2 on real input."""
    assert aoc202605.part2(real_data) == 41879145
