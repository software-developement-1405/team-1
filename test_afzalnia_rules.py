from afzalnia_rules import *


def test_shipping_cost():
    assert shipping_cost(30) == 4.99   # normal
    assert shipping_cost(100) == 0   # normal
    assert shipping_cost(50) == 0   # boundary: exactly 50
    assert shipping_cost(49.99) == 4.99   # boundary: just below 50
    assert shipping_cost(0) == 4.99   #special: zero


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

def test_final_price():
    assert final_price(100, 20) == 80.0
    assert final_price(50, 10) == 45.0
    assert final_price(100, 0) == 100.0
    assert final_price(100, 100) == 0.0
    assert final_price(0, 20) == 0.0

def test_total_price_three_pencils():

    # Arrange
    cart = {"pencil": 3}
    prices = {"pencil": 2.0}

    # Act
    result = total_price(cart, prices)

    # Assert
    assert result == 6.0

def test_cheapest_price():
    pen = 1.5
    book = 12.0
    pencil = 0.5
    prices = {"pen": pen, "book": book, "pencil": pencil} # Arrange
    result = cheapest_price(prices) # Act
    assert result == 0.5 # assert

def test_checkout_flow():
    """Test a checkout flow with a discount and free shipping."""
    total = total_price({"book": 5}, {"book": 15.0}) #check workflow

    total = final_price(total, 20)


    assert total == 60.0
    assert shipping_cost(total) == 0


def test_checkout_flow_with_shipping():

    total = total_price({"book": 5}, {"book": 12.0})

   
    total = final_price(total, 20)

   
    assert total == 48.0
    assert shipping_cost(total) == 4.99