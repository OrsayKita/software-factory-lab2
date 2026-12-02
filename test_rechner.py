from rechner import addiere, durchschnitt


def test_addiere():
    assert addiere(2, 3) == 5


def test_durchschnitt():
    assert durchschnitt([2, 4, 6]) == 4
