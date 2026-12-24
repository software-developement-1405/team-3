# Testing Notes (Azizi)

## Run tests
pytest

## Files
- test_cart.py — original team tests with comments
- test_Azizi_review.py — new review tests for uncovered cases
- test_azizi_rules.py — assert styles, test cases, and integration tests
- test_azizi_fee.py — TDD tests for late_fee

## Cases
- normal: typical inputs (e.g. shipping_cost(30))
- boundary: values on or near thresholds (e.g. 50, 49.99)
- special: unusual inputs (e.g. 0)