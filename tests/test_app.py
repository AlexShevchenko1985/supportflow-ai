from app import add, pending_after_shift, subtract


def test_add_positive_numbers():
    assert add(5, 7) == 12


def test_add_zero():
    assert add(8, 0) == 8


def test_add_negative_numbers():
    assert add(-3, -4) == -7


def test_subtract_positive_result():
    assert subtract(10, 3) == 7


def test_subtract_negative_result():
    assert subtract(3, 10) == -7


def test_subtract_equal_numbers():
    assert subtract(5, 5) == 0


def test_pending_after_shift_positive_numbers():
    assert pending_after_shift(9, 4, 5) == 8


def test_pending_after_shift_all_resolved():
    assert pending_after_shift(5, 5, 10) == 0


def test_pending_after_shift_without_new_tickets():
    assert pending_after_shift(10, 0, 5) == 5
