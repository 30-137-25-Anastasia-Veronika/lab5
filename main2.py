import pytest
import math
from math_operations import *

class TestMathOperations:
    """Тесты для математических операций"""
    
    def test_add(self):
        """Тест сложения"""
        assert add(2, 3) == 5
        assert add(-1, 1) == 0
        assert add(0, 0) == 0
        assert add(2.5, 3.7) == pytest.approx(6.2)
    
    def test_subtract(self):
        """Тест вычитания"""
        assert subtract(5, 3) == 2
        assert subtract(0, 5) == -5
        assert subtract(-1, -1) == 0
    
    # Параметризованные тесты для умножения
    @pytest.mark.parametrize("a,b,expected", [
        (2, 3, 6),
        (0, 5, 0),
        (-2, 3, -6),
        (2.5, 4, 10.0)
    ])
    def test_multiply(self, a, b, expected):
        """Параметризованный тест умножения"""
        assert multiply(a, b) == expected
    
    def test_divide_normal(self):
        """Тест деления с нормальными случаями"""
        assert divide(10, 2) == 5
        assert divide(5, 2) == 2.5
        assert divide(0, 5) == 0
    
    def test_divide_by_zero(self):
        """Тест деления на ноль"""
        with pytest.raises(ValueError, match="Деление на ноль невозможно"):
            divide(10, 0)
    
    @pytest.mark.parametrize("number,expected", [
        (2, True),
        (3, False),
        (0, True),
        (-2, True),
        (-3, False)
    ])
    def test_is_even(self, number, expected):
        """Тест проверки четности чисел"""
        assert is_even(number) == expected
    
    def test_factorial_normal(self):
        """Тест факториала с нормальными значениями"""
        assert factorial(0) == 1
        assert factorial(1) == 1
        assert factorial(5) == 120
        assert factorial(10) == 3628800
    
    def test_factorial_negative(self):
        """Тест факториала с отрицательными числами"""
        with pytest.raises(ValueError, match="Факториал отрицательного числа не определен"):
            factorial(-5)
    
    @pytest.mark.parametrize("base,exponent,expected", [
        (2, 3, 8),
        (5, 0, 1),
        (2, -1, 0.5),
        (4, 0.5, 2),
        (0, 5, 0)
    ])
    def test_power(self, base, exponent, expected):
        """Тест возведения в степень"""
        assert power(base, exponent) == pytest.approx(expected)
    
    @pytest.fixture
    def sample_numbers(self):
        """Фикстура с набором тестовых чисел"""
        return [1, 2, 3, 4, 5]
    
    def test_with_fixture(self, sample_numbers):
        """Тест с использованием фикстуры"""
        for num in sample_numbers:
            result = multiply(num, 2)
            assert result == num * 2
    
    @pytest.mark.slow
    def test_factorial_large_number(self):
        """Медленный тест для большого числа"""
        assert factorial(20) == 2432902008176640000
    
    @pytest.mark.positive
    def test_positive_cases(self):
        """Тесты только с положительными числами"""
        assert add(5, 10) == 15
        assert multiply(3, 7) == 21
        assert is_even(4) == True

class TestAdvancedFeatures:
    """Тесты продвинутых возможностей pytest"""
    
    def test_approx_comparison(self):
        """Тест приближенного сравнения для чисел с плавающей точкой"""
        result = divide(1, 3)
        expected = 0.333333
        assert result == pytest.approx(expected, rel=1e-5)
    
    def test_multiple_exceptions(self):
        """Тест нескольких исключений"""
        with pytest.raises(ValueError):
            divide(10, 0)
        
        with pytest.raises(ValueError):
            factorial(-1)

def pytest_configure(config):
    """Конфигурация pytest для пользовательских маркеров"""
    config.addinivalue_line(
        "markers", "slow: маркировка медленных тестов"
    )
    config.addinivalue_line(
        "markers", "positive: тесты только с положительными числами"
    )