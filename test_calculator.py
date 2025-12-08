import pytest
import calculator

def test_sum():
    kalkulator_test = calculator.Calculator(5, 5)
    assert kalkulator_test.sum() == 10
    kalkulator_test = calculator.Calculator(2.5, 1.5)
    assert kalkulator_test.sum() == 4
    kalkulator_test = calculator.Calculator(-6, -8)
    assert kalkulator_test.sum() == -14
    kalkulator_test = calculator.Calculator(-9, 9)
    assert kalkulator_test.sum() == 0

def test_subtract():
    kalkulator_test = calculator.Calculator(2, 3)
    assert kalkulator_test.subtract() == -1
    kalkulator_test = calculator.Calculator(12, 15)
    assert kalkulator_test.subtract() == -3
    kalkulator_test = calculator.Calculator(123, 22)
    assert kalkulator_test.subtract() == 101
    kalkulator_test = calculator.Calculator(17, 17)
    assert kalkulator_test.subtract() == 0

def test_multiply():
    kalkulator_test = calculator.Calculator(2, 3)
    assert kalkulator_test.multiply() == 6
    kalkulator_test = calculator.Calculator(10, 131)
    assert kalkulator_test.multiply() == 1310
    kalkulator_test = calculator.Calculator(10, 2.5)
    assert kalkulator_test.multiply() == 25
    kalkulator_test = calculator.Calculator(456, 0)
    assert kalkulator_test.multiply() == 0

def test_divide():
    kalkulator_test = calculator.Calculator(30, 10)
    assert kalkulator_test.divide() == 3
    kalkulator_test = calculator.Calculator(5, 2)
    assert kalkulator_test.divide() == 2.5
    kalkulator_test = calculator.Calculator(2, 2)
    assert kalkulator_test.divide() == 1
    kalkulator_test = calculator.Calculator(16, 4)
    assert kalkulator_test.divide() == 4
    kalkulator_test = calculator.Calculator(1, 4)
    assert kalkulator_test.divide() == 0.25
    kalkulator_test = calculator.Calculator(1, 0)
    assert kalkulator_test.divide() == "Nie można dzielić przez zero"




