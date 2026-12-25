from siladeh_rules import is_adult, shipping_cost, final_price, total_price


def test_equal():
    assert shipping_cost(30) == 4.99
    assert total_price({"pen": 2}, {"pen": 1.5}) == 3.0


def test_not_equal():
    assert final_price(80, 10) != 80


def test_true_false():
    assert is_adult(40) is True
    assert is_adult(12) is False


def test_not():
    assert not is_adult(5)
    assert is_adult(25)


def test_in_not_in():
    cart = {"apple": 2}
    assert "apple" in cart
    assert "milk" not in cart


def test_custom_message():
    assert is_adult(20), "A person aged 20 should be an adult"

def test_shipping_cost_cases():
    assert shipping_cost(30) == 4.99      # حالت عادی
    assert shipping_cost(49.99) == 4.99   # درست قبل از مرز ارسال رایگان
    assert shipping_cost(50) == 0         # دقیقاً روی مرز ارسال رایگان
    assert shipping_cost(100) == 0        # بیشتر از مرز ارسال رایگان

def test_checkout_flow():
    total = total_price({"book": 5}, {"book": 15.0})
    total = final_price(total, 20)

    assert total == 60.0
    assert shipping_cost(total) == 0


def test_checkout_flow_with_shipping_fee():
    total = total_price({"book": 5}, {"book": 12.0})
    total = final_price(total, 20)

    assert total == 48.0
    assert shipping_cost(total) == 4.99