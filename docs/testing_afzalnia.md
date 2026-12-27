## Run tests

```bash
pytest

Files
- afzalnia_rules.py: Shop functions.
- test_afzalnia_rules.py: Tests for shop functions.
- test_afzalnia_fee.py: Tests for late fee using TDD.
Cases
- Normal cases: Regular inputs.
- Boundary cases: 50 euros shipping threshold and discount limits.
- Special cases: Zero price and zero shipping order.
- Integration tests: Complete checkout flow.