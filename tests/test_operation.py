from src.math_operations import add_numbers, sub_numbers
def test_add_numbers():
    assert add_numbers(1, 2) == 3
def test_sub_numbers():
    assert sub_numbers(2, 1) == 1