import pytest

from pythonpr import max_profit

@pytest.mark.parametrize("price, expected", [
    ([7, 1, 5, 3, 6, 4],5),
    ([7, 6, 4, 3, 1],0),
    ([],0),
    ([7, 1, 5, 3],5),
])
def test_max_profit(price, expected):
    assert max_profit(price) == expected

    