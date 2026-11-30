from p1 import * 
import pytest 

# def test_add():
#     assert add(2,2)==4 

# def test_add1():
#     assert add(2,3)==5


@pytest.mark.parametrize("a,b",[(2,2),(2,3),(4,5),])
def test_add(a,b):
    result = add(a,b)
    assert result == a+b