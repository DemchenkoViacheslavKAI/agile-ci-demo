"""Простий модуль для демонстрації юніт-тестування та CI/CD (лабораторна робота 4)."""


def factorial(n: int) -> int:
    """Повертає n! для цілого n >= 0."""
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("n має бути цілим числом")
    if n < 0:
        raise ValueError("факторіал визначений лише для n >= 0")
    result = 1
    for k in range(2, n + 1):
        result *= k
    return result


def is_even(n: int) -> bool:
    """Повертає True, якщо n — парне."""
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("n має бути цілим числом")
    return n % 2 == 0


def is_prime(n: int) -> bool:
    """Повертає True, якщо n — просте число."""
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("n має бути цілим числом")
    if n < 2:
        return False
    k = 2
    while k * k <= n:
        if n % k == 0:
            return False
        k += 1
    return True
