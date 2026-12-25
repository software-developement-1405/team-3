from cart import total_price

def test_total_price_empty_cart():
    assert total_price({}, {"pen": 1.5}) == 0  # بررسی قیمت کل سبد خالی