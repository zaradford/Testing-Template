"""
Tests for the calculator module.
"""
import pytest
from calculator import Calculator


class TestCalculator:
    """Test suite for Calculator class."""

    def test_add_positive_numbers(self):
        """Test addition of positive numbers."""
        assert Calculator.add(5, 3) == 8
        assert Calculator.add(10, 20) == 30

    def test_add_negative_numbers(self):
        """Test addition with negative numbers."""
        assert Calculator.add(-5, -3) == -8
        assert Calculator.add(-10, 5) == -5

    def test_subtract(self):
        """Test subtraction."""
        assert Calculator.subtract(10, 3) == 7
        assert Calculator.subtract(5, 10) == -5

    def test_multiply(self):
        """Test multiplication."""
        assert Calculator.multiply(5, 3) == 15
        assert Calculator.multiply(-2, 4) == -8
        assert Calculator.multiply(0, 100) == 0

    def test_divide(self):
        """Test division."""
        assert Calculator.divide(10, 2) == 5.0
        assert Calculator.divide(7, 2) == 3.5

    def test_divide_by_zero(self):
        """Test that division by zero raises ValueError."""
        with pytest.raises(ValueError, match="Cannot divide by zero"):
            Calculator.divide(10, 0)

    def test_power(self):
        """Test power operation."""
        assert Calculator.power(2, 3) == 8
        assert Calculator.power(5, 2) == 25
        assert Calculator.power(10, 0) == 1

    def test_add_floats(self):
        """Test addition with floating point numbers."""
        result = Calculator.add(0.1, 0.2)
        assert pytest.approx(result, 0.001) == 0.3

    def test_multiply_by_zero(self):
        """Test multiplication by zero."""
        assert Calculator.multiply(100, 0) == 0
        assert Calculator.multiply(0, 0) == 0
