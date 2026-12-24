from cart import *


def test_existing():
    assert add_item({}, "pen", 2) == {"pen": 2}                    # add new item to empty cart
    assert total_price({"pen": 2}, {"pen": 1.5}) == 3.0            # total price of 2 pens at 1.5 each
    assert item_count({"pen": 2, "book": 1}) == 3                  # count of all items in cart
    assert cheapest_price({"pen": 1.5, "book": 12.0}) == 1.5       # cheapest item price in cart


def test_remove_item():
    assert remove_item({"pen": 2, "book": 1}, "pen") == {"book": 1}  # remove existing item
    assert remove_item({"book": 1}, "pen") == {"book": 1}            # remove item not in cart (no change)


def test_format_receipt():
    assert format_receipt({"pen": 2}, {"pen": 1.5}) == "pen x 2 = 3.0\nTotal: 3.0"  # receipt text format


def test_shipping_cost():
    assert shipping_cost(49.99) == 4.99    # just below free-shipping threshold
    assert shipping_cost(50) == 0          # exactly at free-shipping threshold


def test_price_with_vat():
    assert price_with_vat(100) == 120.0        # default 20% VAT
    assert price_with_vat(50, 0.1) == 55.0     # custom 10% VAT


def test_clear_cart():
    c = clear_cart({"pen": 1})
    assert c == {} and is_empty(c)             # cleared cart is empty dict and is_empty is True


def test_most_expensive_item():
    assert most_expensive_item(
        {"pen": 2, "book": 1},
        {"pen": 1.5, "book": 12.0}
    ) == "book"                                # most expensive item is book

    assert most_expensive_item(
        {},
        {"pen": 1.5, "book": 12.0}
    ) is None                                  # empty cart returns None


def test_apply_coupon_code():
    assert apply_coupon_code(200, "OFF10") == 180.0   # 10% coupon
    assert apply_coupon_code(200, "OFF20") == 160.0   # 20% coupon
    assert apply_coupon_code(200, "XYZ") == 200        # invalid coupon, no change


def test_is_empty():
    assert is_empty({}) is True                # empty cart
    assert is_empty({"pen": 1}) is False       # cart with one item


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_") and callable(fn):
            fn()
    print("OK")