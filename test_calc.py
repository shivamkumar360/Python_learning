from calculator import add,subtract

def test_add():
    assert add(2, 3) == 5



def test_sub():
    assert subtract(10,5)==5
    assert subtract(5,10)==-5
    assert subtract(5,5)==0


import pytest
from calculator import divide

@pytest.mark.parametrize("a,b,expected",[(10,2,5),(20,4,5),(9,3,3),(7,2,3.5),(0, 5, 0)])

def test_divide(a,b,expected):
    assert divide(a,b) == expected

def test_divide_by_zero():
    with pytest.raises(ValueError):
        divide(10, 0)