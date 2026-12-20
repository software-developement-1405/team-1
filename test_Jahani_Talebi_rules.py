from Jahani_Talebi_rules import *


def test_shipping_cost():
    assert shipping_cost(30) == 4.99
    assert total_price({"pen": 2}, {"pen": 1.5}) == 3.0
    assert final_price(80, 10) != 80

def is_adult():
    assert is_adult(40) is True, "40 must be adult"
    assert is_adult(12) is False
    assert not is_adult(5)
    assert is_adult(25)

def check_list():
    cart = {"apple": 2}
    assert "apple" in cart
    assert "milk" not in cart