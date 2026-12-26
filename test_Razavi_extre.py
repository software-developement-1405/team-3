import pytest
from Razavi_rules import shipping_cost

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

@pytest.mark.parametrize("total,expected", [
    (30, 4.99),
    (49.99, 4.99),
    (50, 0),
    (100, 0),
])
def test_shipping_cost_param(total, expected):
    assert shipping_cost(total) == expected