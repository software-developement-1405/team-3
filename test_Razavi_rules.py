from Razavi_rules import is_adult, shipping_cost, final_price, total_price

def test_is_adult():
    assert is_adult(30) is True      # adult
    assert is_adult(18) is True      # boundary
    assert is_adult(17) is False     # under 18
    assert not is_adult(0)           # special: baby

def test_cart_membership():
    cart = {"apple": 2, "pen": 1}
    assert "apple" in cart
    assert "milk" not in cart

def test_shipping_cost():
    assert shipping_cost(30) == 4.99      # normal
    assert shipping_cost(100) == 0        # normal
    assert shipping_cost(50) == 0         # boundary
    assert shipping_cost(49.99) == 4.99   # boundary
    assert shipping_cost(0) == 4.99       # special

def test_final_price():
    assert final_price(100, 0) == 100     # normal: 0%
    assert final_price(80, 10) == 72      # normal: 10%
    assert final_price(100, 100) == 0     # boundary: 100%
    assert final_price(0, 50) == 0        # special: price 0

def test_total_price_three_pencils():
    cart = {"pencil": 3}                  # Arrange
    prices = {"pencil": 2.0}
    result = total_price(cart, prices)    # Act
    assert result == 6.0                  # Assert


def test_checkout_flow():
    total = total_price({"book": 5}, {"book": 15.0})  # 75.0
    total = final_price(total, 20)                    # 60.0
    assert total == 60.0
    assert shipping_cost(total) == 0

def test_checkout_flow_under_50():
    total = total_price({"book": 5}, {"book": 12.0})  # 60.0
    total = final_price(total, 20)                    # 48.0
    assert total == 48.0
    assert shipping_cost(total) == 4.99