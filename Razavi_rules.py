def is_adult(age):
    return age >= 18

def shipping_cost(total):
    if total >= 50:
        return 0
    return 4.99

def final_price(price, discount_percent):
    return round(price * (1 - discount_percent / 100), 2)

def total_price(cart, prices):
    return sum(prices[item] * qty for item, qty in cart.items())


def late_fee(days):
    return min(days , 10)