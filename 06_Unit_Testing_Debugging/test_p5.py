import pytest 
from p5 import *

def test_age():
    with pytest.raises(ValueError):
        check_age(5)