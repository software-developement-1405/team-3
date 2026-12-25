from siladeh_rules import late_fee


def test_late_fee_small_delay():
    assert late_fee(3) == 3

def test_late_fee_maximum():
    assert late_fee(30) == 10