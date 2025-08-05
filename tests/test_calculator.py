import pytest
from app.calculator import Calculator

class TestCalculator:
    def setup_method(self):
        self.calc = Calculator()

    def test_add(self):
        assert self.calc.add(2, 3) == 5

    def test_subtract(self):
        assert self.calc.subtract(10, 5) == 5

    def test_multiply(self):
        assert self.calc.multiply(4, 2) == 8

    def test_divide(self):
        assert self.calc.divide(20, 4) == 5
