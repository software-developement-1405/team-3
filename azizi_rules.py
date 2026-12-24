def is_adult(age):
    """Return True if age is 18 or older."""
    return age >= 18


def shipping_cost(total):
    """Return shipping cost in euros.

    Orders of 50 euros or more ship for free.
    """
    # Free shipping starts at exactly 50 euros (company rule)
    if total >= 50:
        return 0
    return 4.99


def final_price(price, discount_percent):
    """Return final price after applying a percentage discount."""
    return round(price * (1 - discount_percent / 100), 2)


def total_price(cart, prices):
    """Return total price of all items in cart using the prices map."""
    return sum(prices[item] * qty for item, qty in cart.items())


def late_fee(days):
    """Return library late fee in euros, capped at 10 euros."""
    return min(days, 10)