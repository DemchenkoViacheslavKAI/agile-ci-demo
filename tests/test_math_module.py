import pytest

from math_module import factorial, is_even, is_prime


def test_factorial_basic():
    assert factorial(5) == 120
    assert factorial(0) == 1
    assert factorial(1) == 1


@pytest.mark.parametrize(
    "n, expected",
    [(2, 2), (3, 6), (4, 24), (10, 3628800)],
)
def test_factorial_parametrized(n, expected):
    assert factorial(n) == expected


def test_factorial_negative_raises():
    with pytest.raises(ValueError):
        factorial(-1)


@pytest.mark.parametrize("bad", [2.5, "5", None, True])
def test_factorial_wrong_type_raises(bad):
    with pytest.raises(TypeError):
        factorial(bad)


@pytest.mark.parametrize(
    "n, expected",
    [(0, True), (1, False), (2, True), (-3, False), (-4, True), (1000, True)],
)
def test_is_even(n, expected):
    assert is_even(n) is expected


def test_is_even_wrong_type_raises():
    with pytest.raises(TypeError):
        is_even(3.0)


@pytest.mark.parametrize(
    "n, expected",
    [
        (-7, False), (0, False), (1, False), (2, True), (3, True),
        (4, False), (17, True), (21, False), (97, True),
    ],
)
def test_is_prime(n, expected):
    assert is_prime(n) is expected


def test_is_prime_wrong_type_raises():
    with pytest.raises(TypeError):
        is_prime("7")
