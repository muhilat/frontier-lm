from vector import Vector

import pytest


def test_add():
    result = Vector([1, 2]) + Vector([3, 4])
    assert result.values == [4, 6]


def test_dot():
    assert Vector([1, 2, 3]).dot(Vector([4, 5, 6])) == 32


def test_add_leaves_originals_unchanged():
    a = Vector([1, 2])
    b = Vector([3, 4])
    a + b
    assert a.values == [1, 2]
    assert b.values == [3, 4]


def test_mismatched_lengths_raise_value_error():
    a = Vector([1, 2])
    b = Vector([1])
    with pytest.raises(ValueError):
        a + b
    with pytest.raises(ValueError):
        a.dot(b)
