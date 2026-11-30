from p1 import *
import pytest

def test_add():
    assert add(2,3)==5

def test_multiply():
    assert multiply(2,3)==6

def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        divide(10,0)
