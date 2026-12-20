from cart import *


def test_existing():
    assert add_item({}, "pen", 2) == {"pen": 2}
    assert total_price({"pen": 2}, {"pen": 1.5}) == 3.0 #check total price
    assert item_count({"pen": 2, "book": 1}) == 3
    assert cheapest_price({"pen": 1.5, "book": 12.0}) == 1.5
    assert is_empty({}) is True #cart is empty
    assert is_empty({"pen": 1}) is False #cart is not empty


# Add one test function per story below, for example:
# def test_remove_item():
#     assert remove_item({"pen": 2, "book": 1}, "pen") == {"book": 1}

def test_most_expensive_item():
    assert most_expensive_item({"pen": 2, "book": 1}, {"pen": 1.5, "book": 12.0}) == "book"
    assert most_expensive_item({}, {}) is None

def test_shipping_cost():
    assert shipping_cost(49.99) == 4.99
    assert shipping_cost(50) == 0
    assert shipping_cost(100) == 0
def test_remove_item():
    assert remove_item({"pen": 2, "book": 1}, "pen") == {"book": 1}
    assert remove_item({"book": 1}, "pen") == {"book": 1}

def test_apply_coupon_code():
    assert apply_coupon_code(200, "OFF10") == 180.0
    assert apply_coupon_code(200, "OFF20") == 160.0
    assert apply_coupon_code(200, "INVALID") == 200


def test_price_with_vat():
    assert price_with_vat(100) == 120.0
    assert price_with_vat(50, 0.1) == 55.0


def test_clear_cart():
    c = clear_cart({"pen": 1})
    assert c == {} and is_empty(c)

    
def test_format_receipt():
    assert format_receipt(
        {"pen": 2},
        {"pen": 1.5}
    ) == "pen x 2 = 3.0\nTotal: 3.0"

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

    
if __name__ == "__main__":
    # every test_* function in this file runs here
    for name, fn in list(globals().items()):
        if name.startswith("test_") and callable(fn):
            fn()
    print("OK")


    
