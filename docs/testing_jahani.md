## Run tests

```bash
pytest

Files
- Jahani_rules.py: Shop functions.
- test_jahani_rules.py: Tests for shop functions.
- test_jahani_fee.py: Tests for late fee using TDD.
Cases
- Normal cases: Regular inputs.
- Boundary cases: 50 euros shipping threshold and discount limits.
- Special cases: Zero price and zero shipping order.
- Integration tests: Complete checkout flow.