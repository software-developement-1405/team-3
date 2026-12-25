def is_adult(age):
    """Check whether a person is 18 or older."""
    return age >= 18


def shipping_cost(total):
    """Calculate shipping cost based on the order total."""
    # Free shipping starts at exactly 50 euros (company rule).
    if total >= 50:
        return 0
    return 4.99


def final_price(price, discount_percent):
    """Calculate the final price after applying a discount."""
    return round(price * (1 - discount_percent / 100), 2)


def total_price(cart, prices):
    """Calculate the total price of all items in the cart."""
    return sum(prices[item] * qty for item, qty in cart.items())


def late_fee(days):
    """Calculate late fee, capped at 10."""
    return min(days, 10)