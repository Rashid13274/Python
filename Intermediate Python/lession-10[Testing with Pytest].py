# ─────────────────────────────────────────────
# INTERMEDIATE L10 — Testing with pytest
# Install:   pip install pytest
# Run all:   pytest
# Verbose:   pytest -v
# One file:  pytest test_calc.py -v
# ─────────────────────────────────────────────

# ── calculator.py (the code we are testing) ───
class Calculator:
    def add(self, a, b):        return a + b
    def subtract(self, a, b):   return a - b
    def multiply(self, a, b):   return a * b
    def power(self, base, exp): return base ** exp
    def is_even(self, n):       return n % 2 == 0

    def divide(self, a, b):
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero")
        return a / b


# ── test_calculator.py (the test file) ────────
# Rules:
#   File must start with:     test_
#   Function must start with: test_
#   Use 'assert' to verify expected values

import pytest

class TestCalculator:

    def setup_method(self):
        """Runs BEFORE each test — fresh instance."""
        self.calc = Calculator()

    # ── Normal tests ──────────────────────────
    def test_add_positive(self):
        assert self.calc.add(5, 3) == 8

    def test_add_negative(self):
        assert self.calc.add(-5, -3) == -8

    def test_subtract(self):
        assert self.calc.subtract(10, 4) == 6
        assert self.calc.subtract(0, 5)  == -5

    def test_multiply(self):
        assert self.calc.multiply(4, 5)   == 20
        assert self.calc.multiply(0, 100) == 0

    def test_power(self):
        assert self.calc.power(2, 10) == 1024
        assert self.calc.power(5, 0)  == 1    # x^0 = 1

    def test_is_even(self):
        assert self.calc.is_even(4) is True
        assert self.calc.is_even(7) is False

    # ── Exception tests ───────────────────────
    def test_divide_by_zero(self):
        # Verifies that ZeroDivisionError IS raised
        # If divide(10,0) does NOT raise → test FAILS
        with pytest.raises(ZeroDivisionError):
            self.calc.divide(10, 0)

    def test_divide_float(self):
        # Float precision issue: use approx()
        assert self.calc.divide(1, 3) == pytest.approx(0.333, rel=1e-3)


# ── @parametrize — test many inputs in one shot ─
@pytest.mark.parametrize("a, b, expected", [
    (2,    3,   5),
    (0,    0,   0),
    (-1,   1,   0),
    (100, 200, 300),
])
def test_add_many(a, b, expected):
    """Runs as 4 separate tests automatically."""
    assert Calculator().add(a, b) == expected


# ── Reading pytest output ─────────────────────
# PASSED → test worked correctly
# FAILED → your assertion is wrong — code has a bug
# ERROR  → exception before assertion ran
#
# Coverage (how much code is tested):
# pip install pytest-cov
# pytest --cov=calculator --cov-report=term-missing