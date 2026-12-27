import pytest
from calculator import divide


def test_divide_by_zero():
    with pytest.raises(ValueError):
        divide(10, 0)


def test_divide_by_zero_message():
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        divide(5, 0)


def test_divide_negative_numbers():
    assert divide(-10, 2) == -5


def test_divide_zero_numerator():
    assert divide(0, 5) == 0