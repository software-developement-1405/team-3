
# Testing Documentation - Siladeh

## Run tests

To run all tests, use:

```bash
pytest
```

To run a specific test file, use:

```bash
pytest test_siladeh_rules.py
```

## Files

- `test_siladeh_review.py`: Tests for an empty shopping cart.
- `test_siladeh_rules.py`: Tests for assertions, shipping costs and checkout.
- `test_siladeh_aaa.py`: Tests using Arrange, Act, Assert.
- `test_siladeh_fee.py`: Tests for late fee calculation.
- `siladeh_rules.py`: Contains the functions used in the tests.

## Cases

- Normal case: Shipping cost for an order below 50 euros is 4.99.
- Boundary case: An order of exactly 50 euros has free shipping.
- Special case: An empty cart has a total price of zero.
- Discount case: A 20% discount is applied to the original price.
- Late fee case: The late fee cannot be more than 10.
- Integration case: Checkout calculates the final price and shipping cost correctly.
