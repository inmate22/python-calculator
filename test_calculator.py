from calculator import add, subtract, multiply, divide
import pytest

def test_add():
    assert add(10, 5) == pytest.approx(15)

def test_subtract():
    assert subtract(10, 5) == pytest.approx(5)

def test_multiply():
    assert multiply(10, 5) == pytest.approx(50)

def test_divide():
    assert divide(10, 5) == pytest.approx(2)

def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        divide(10, 0)

def test_add_negative_numbers():
    assert add(-10, -5) == pytest.approx(-15)

def test_subtract_decimals():
    assert subtract(10.5, 2.5) == pytest.approx(8.0)

def test_multiply_by_zero():
    assert multiply(10, 0) == pytest.approx(0)

def test_divide_negative_numbers():
    assert divide(-20, 5) == pytest.approx(-4.0)

def test_add_decimals():
    assert add(0.1, 0.2) == pytest.approx(0.3)