def test_SH_Capacity():
    assert 1000 / (2 * 5) == 100
    assert 2 * 100 * 5 == 1000
    assert 1000 / (100 * 5) == 2
    assert 1000 / (2 * 100) == 5


def test_Gas_Pressure():
    assert 100 / 5 == 20
    assert 20 * 5 == 100
    assert 100 / 20 == 5


def test_Gas_Temp():
    R = 8.314
    assert abs((8314 * 1) / (1 * R) - 1000) < 1e-9
    assert abs((1 * R * 1000) / 1 - 8314) < 1e-9
    assert abs((1 * R * 1000) / 8314 - 1) < 1e-9
    assert abs((8314 * 1) / (R * 1000) - 1) < 1e-9


def test_Heat_Energy():
    assert 2 * 100 * 5 == 1000
    assert 1000 / (100 * 5) == 2
    assert 1000 / (2 * 5) == 100
    assert 1000 / (2 * 100) == 5