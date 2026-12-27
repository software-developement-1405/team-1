from afzalnia_rules import late_fee

def test_late_fee_three_days():
    """Test that the late fee is calculated correctly for 3 days."""
    assert late_fee(3) == 3


def test_late_fee_max():
    """Test that the late fee is capped at 10 days."""
    assert late_fee(30) == 10