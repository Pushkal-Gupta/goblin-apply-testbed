from numtools import clamp


def test_clamp():
    assert clamp(5, 0, 3) == 3
    assert clamp(-1, 0, 3) == 0
    assert clamp(2, 0, 3) == 2


def test_is_even():
    from numtools import is_even

    assert is_even(4)
    assert not is_even(7)
