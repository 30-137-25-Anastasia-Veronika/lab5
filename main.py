def add(a: float, b: float) -> float:
    return a + b

def subtract(a: float, b: float) -> float:
    return a - b

def multiply(a: float, b: float) -> float:
    return a * b

def divide(a: float, b: float) -> float:
    if b == 0:
        raise value("Деление на ноль невозможно")
    return a / b

def is_even(a: int) -> bool:
    return a % 2 == 0

def factorial(n: int) -> int:
    if n < 0:
        raise value("Факториал отрицательного числа не определен")
    if n == 0:
        return 1
    return n * factorial(n - 1)

def power(a: float, b: float) -> float:
    return a ** b
    