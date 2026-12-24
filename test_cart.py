from cart import *


def test_existing():
    assert add_item({}, "pen", 2) == {"pen": 2}
    assert total_price({"pen": 2}, {"pen": 1.5}) == 3.0
    assert item_count({"pen": 2, "book": 1}) == 3
    assert cheapest_price({"pen": 1.5, "book": 12.0}) == 1.5


# Add one test function per story below, for example:
# def test_remove_item():
#     assert remove_item({"pen": 2, "book": 1}, "pen") == {"book": 1}



def test_remove_item():
    assert remove_item({"pen": 2, "book": 1}, "pen") == {"book": 1}
    assert remove_item({"book": 1}, "pen") == {"book": 1}
    
def test_format_receipt():
    assert format_receipt({"pen": 2}, {"pen": 1.5}) == "pen x 2 = 3.0\nTotal: 3.0"

def test_shipping_cost():
    assert shipping_cost(49.99) == 4.99
    assert shipping_cost(50) == 0 

def test_price_with_vat():
    assert price_with_vat(100) == 120.0
    assert price_with_vat(50, 0.1) == 55.0 
    
def test_clear_cart():
    c = clear_cart({"pen": 1})
    assert c == {} and is_empty(c)

def test_most_expensive_item():
    assert most_expensive_item(
        {"pen": 2, "book": 1},
        {"pen": 1.5, "book": 12.0}
    ) == "book"

    assert most_expensive_item(
        {},
        {"pen": 1.5, "book": 12.0}
    ) is None
    

def test_apply_coupon_code():
    assert apply_coupon_code(200, "OFF10") == 180.0
    assert apply_coupon_code(200, "OFF20") == 160.0
    assert apply_coupon_code(200, "XYZ") == 200
    


def test_is_empty():   #empty
    assert is_empty({}) is True   #222
    assert is_empty({"pen": 1}) is False  #111


if __name__ == "__main__":
    # every test_* function in this file runs here
    for name, fn in list(globals().items()):
        if name.startswith("test_") and callable(fn):
            fn()
    print("OK")
