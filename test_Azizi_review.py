from cart import *


def test_add_item_to_non_empty_cart():
    # adding to a cart that already has items
    assert add_item({"pen": 2}, "book", 1) == {"pen": 2, "book": 1}


def test_total_price_multiple_items():
    # total price with more than one item type
    assert total_price({"pen": 2, "book": 1}, {"pen": 1.5, "book": 12.0}) == 15.0


def test_is_empty_multiple_items():
    # cart with multiple items is not empty
    assert is_empty({"pen": 1, "book": 2}) is False