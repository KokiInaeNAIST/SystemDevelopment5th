"""
Test suite for the Calculator class.
"""

import pytest
from calculator.calculator import Calculator, InvalidInputException


class TestAddition:
    """Tests for the add method."""

    def test_add_positive_numbers(self):
        """Test adding two positive numbers."""
        # Arrange
        calc = Calculator()
        a = 5
        b = 3
        expected = 8

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_negative_numbers(self):
        """Test adding two negative numbers."""
        # Arrange
        calc = Calculator()
        a = -5
        b = -3
        expected = -8

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_positive_and_negative(self):
        """Test adding positive and negative numbers."""
        # Arrange
        calc = Calculator()
        a = 5
        b = -3
        expected = 2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_negative_and_positive(self):
        """Test adding negative and positive numbers."""
        # Arrange
        calc = Calculator()
        a = -5
        b = 3
        expected = -2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_positive_with_zero(self):
        """Test adding positive number with zero."""
        # Arrange
        calc = Calculator()
        a = 5
        b = 0
        expected = 5

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_zero_with_positive(self):
        """Test adding zero with positive number."""
        # Arrange
        calc = Calculator()
        a = 0
        b = 5
        expected = 5

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_floats(self):
        """Test adding floating point numbers."""
        # Arrange
        calc = Calculator()
        a = 2.5
        b = 3.7
        expected = 6.2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == pytest.approx(expected)


@pytest.fixture
def calc():
    return Calculator()


@pytest.mark.parametrize("a,b,expected", [(10, 3, 7), (-2, -4, 2), (0, 3, -3), (2.5, 1, 1.5)])
def test_subtract(calc, a, b, expected):
    result = calc.subtract(a, b)
    assert result == expected


@pytest.mark.parametrize("a,b,expected", [(4, 5, 20), (-2, 3, -6), (0, 4, 0), (1.5, 3, 4.5)])
def test_multiply(calc, a, b, expected):
    result = calc.multiply(a, b)
    assert result == expected


@pytest.mark.parametrize("a,b,expected", [(7, 2, 3.5), (3, -2, -1.5), (0, 2, 0), (1, 0.5, 2)])
def test_divide(calc, a, b, expected):
    result = calc.divide(a, b)
    assert result == expected


def test_divide_by_zero(calc):
    with pytest.raises(ValueError, match="^Cannot divide by zero$"):
        calc.divide(3, 0)


@pytest.mark.parametrize("operation", ["add", "subtract", "multiply", "divide"])
@pytest.mark.parametrize("invalid", [-1_000_001, 1_000_001])
@pytest.mark.parametrize("position", [0, 1])
def test_out_of_range_operand(calc, operation, invalid, position):
    operands = [2, 3]
    operands[position] = invalid
    with pytest.raises(InvalidInputException):
        getattr(calc, operation)(*operands)


@pytest.mark.parametrize("limit", [-1_000_000, 1_000_000])
def test_both_limits_are_inclusive(calc, limit):
    assert calc.add(limit, limit) == 2 * limit
    assert calc.subtract(limit, -limit) == 2 * limit
    assert calc.multiply(limit, limit) == 1_000_000_000_000
    assert calc.divide(limit, limit) == 1
