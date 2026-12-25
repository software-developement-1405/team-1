from Jahani_rules import *


def test_shipping_cost():
    assert shipping_cost(30) == 4.99


def test_is_adult():
    assert is_adult(30) is True
    assert is_adult(18) is True
    assert is_adult(17) is False
    assert not is_adult(0)


def test_cart_membership():
    cart = {"pen": 2, "book": 1}

    assert "pen" in cart
    assert "book" in cart
    assert "milk" not in cart