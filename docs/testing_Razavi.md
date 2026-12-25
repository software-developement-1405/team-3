# Run tests
pytest

# Files
- test_Razavi_review.py: review tests from previous sprint
- test_Razavi_rules.py: tests for shop rules and integration flow
- test_Razavi_fee.py: TDD tests for late_fee

# Cases
- normal: regular orders and regular discounts
- boundary: exactly 50 euros shipping threshold, 0% and 100% discount
- special: zero order, zero price, zero age