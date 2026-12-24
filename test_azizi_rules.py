from azizi_rules import is_adult, shipping_cost, final_price, total_price

def test_shipping_cost():
    assert shipping_cost(30) == 4.99      # normal case
    assert shipping_cost(100) == 0        # normal case
    assert shipping_cost(50) == 0         # boundary: exactly 50
    assert shipping_cost(49.99) == 4.99   # boundary: just below 50
    assert shipping_cost(0) == 4.99       # special: zero order

def test_is_adult():
    assert is_adult(30) is True        # normal adult
    assert is_adult(18) is True        # boundary: exactly 18
    assert is_adult(17) is False       # boundary: just below 18
    assert not is_adult(0)             # special: age zero

def test_cart_membership():
    cart = {"apple": 2, "pen": 1}
    assert "apple" in cart             # apple is in cart
    assert "pen" in cart               # pen is in cart
    assert "milk" not in cart          # milk is not in cart
    
def test_final_price():
    assert final_price(80, 0) == 80       # normal: no discount
    assert final_price(80, 10) == 72      # normal: 10% off
    assert final_price(80, 100) == 0      # boundary: 100% off
    assert final_price(0, 10) == 0        # special: zero price
    
def test_total_price_three_pencils():
    cart = {"pencil": 3}                  # Arrange
    prices = {"pencil": 2.0}              # Arrange
    result = total_price(cart, prices)    # Act
    assert result == 6.0                  # Assert

def test_checkout_flow():
    total = total_price({"book": 5}, {"book": 15.0})  # 75.0
    total = final_price(total, 20)                    # 60.0
    assert total == 60.0
    assert shipping_cost(total) == 0


def test_checkout_flow_second():
    total = total_price({"book": 5}, {"book": 12.0})  # 60.0
    total = final_price(total, 20)                    # 48.0
    assert total == 48.0
    assert shipping_cost(total) == 4.99