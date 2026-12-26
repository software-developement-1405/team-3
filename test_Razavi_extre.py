import pytest

def divide(a, b):
    return a / b

def check_positive(n):
    if n < 0:
        raise ValueError("negative not allowed")
    return n

def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        divide(1, 0)

def test_negative_raises():
    with pytest.raises(ValueError):
        check_positive(-1)