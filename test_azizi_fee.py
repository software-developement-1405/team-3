from azizi_rules import late_fee

def test_late_fee_three_days():
    assert late_fee(3) == 3
    
def test_late_fee_max():
    assert late_fee(30) == 10