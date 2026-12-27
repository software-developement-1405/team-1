
from cart import is_empty

def test_is_empty():
    assert is_empty({}) is True # empty cart
    assert is_empty({"pen": 1}) is False # cart with one item
    
    