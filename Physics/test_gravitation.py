import gravitation

G = gravitation.G


def close(a, b):
    """True when a and b are the same apart from a tiny rounding difference (0.1%)"""
    return abs(a - b) <= abs(b) * 0.001


# Earth and Moon numbers used in several tests:
# m1 = 5.97e24 kg, m2 = 7.35e22 kg, r = 3.84e8 m  ->  F = 1.986e20 N, E = -7.626e28 J

# ------------- Force:  F = G*m1*m2 / r**2 ----------------------

def test_fForce():                                  # (m1, m2, r)
    assert close(gravitation.fForce(1, 1, 1), G)
    assert close(gravitation.fForce(1, 1, 2), G / 4)
    assert close(gravitation.fForce(2, 3, 1), 6 * G)
    assert close(gravitation.fForce(5.97e24, 7.35e22, 3.84e8), 1.986e20)


def test_m1Force():                                 # (F, m2, r)
    assert close(gravitation.m1Force(G, 1, 1), 1)
    assert close(gravitation.m1Force(6 * G, 3, 1), 2)
    assert close(gravitation.m1Force(1.986e20, 7.35e22, 3.84e8), 5.97e24)


def test_m2Force():                                 # (F, m1, r)
    assert close(gravitation.m2Force(G, 1, 1), 1)
    assert close(gravitation.m2Force(6 * G, 2, 1), 3)
    assert close(gravitation.m2Force(1.986e20, 5.97e24, 3.84e8), 7.35e22)


def test_rForce():                                  # (F, m1, m2)
    assert close(gravitation.rForce(G, 1, 1), 1)
    assert close(gravitation.rForce(G / 4, 1, 1), 2)
    assert close(gravitation.rForce(1.986e20, 5.97e24, 7.35e22), 3.84e8)


# ------------- Acceleration:  g = G*m1 / r**2 --------------------

def test_gAcc():                                    # (m1, r)
    assert close(gravitation.gAcc(1, 1), G)
    assert close(gravitation.gAcc(1, 2), G / 4)
    assert close(gravitation.gAcc(5.97e24, 6.371e6), 9.816)


def test_m1Acc():                                   # (g, r)
    assert close(gravitation.m1Acc(G, 1), 1)
    assert close(gravitation.m1Acc(G / 4, 2), 1)
    assert close(gravitation.m1Acc(9.816, 6.371e6), 5.97e24)


def test_rAcc():                                    # (g, m1)
    assert close(gravitation.rAcc(G, 1), 1)
    assert close(gravitation.rAcc(G / 4, 1), 2)
    assert close(gravitation.rAcc(9.816, 5.97e24), 6.371e6)


# ------------- Potential energy:  E = -G*m1*m2 / r ---------------
# The energy is always NEGATIVE. When E is a known value, we give its size (positive)

def test_ePotential():                              # (m1, m2, r)
    assert close(gravitation.ePotential(1, 1, 1), -G)
    assert close(gravitation.ePotential(1, 1, 2), -G / 2)
    assert close(gravitation.ePotential(5.97e24, 7.35e22, 3.84e8), -7.626e28)


def test_potential_energy_is_negative():
    assert gravitation.ePotential(1, 1, 1) < 0
    assert gravitation.ePotential(2, 3, 4) < 0
    assert gravitation.ePotential(5.97e24, 7.35e22, 3.84e8) < 0


def test_m1Potential():                             # (E size, m2, r)
    assert close(gravitation.m1Potential(G, 1, 1), 1)
    assert close(gravitation.m1Potential(7.626e28, 7.35e22, 3.84e8), 5.97e24)


def test_m2Potential():                             # (E size, m1, r)
    assert close(gravitation.m2Potential(G, 1, 1), 1)
    assert close(gravitation.m2Potential(7.626e28, 5.97e24, 3.84e8), 7.35e22)


def test_rPotential():                              # (E size, m1, m2)
    assert close(gravitation.rPotential(G, 1, 1), 1)
    assert close(gravitation.rPotential(G / 2, 1, 1), 2)
    assert close(gravitation.rPotential(7.626e28, 5.97e24, 7.35e22), 3.84e8)


# ------------- Orbital velocity:  v = sqrt(G*m1 / r) -------------

def test_vOrbital():                                # (m1, r)
    assert close(gravitation.vOrbital(1, 1), G ** 0.5)
    assert close(gravitation.vOrbital(4, 1), 2 * G ** 0.5)
    assert close(gravitation.vOrbital(5.97e24, 6.4e6), 7890)


def test_m1Orbital():                               # (v, r)
    assert close(gravitation.m1Orbital(G ** 0.5, 1), 1)
    assert close(gravitation.m1Orbital(7890, 6.4e6), 5.97e24)


def test_rOrbital():                                # (v, m1)
    assert close(gravitation.rOrbital(G ** 0.5, 1), 1)
    assert close(gravitation.rOrbital(7890, 5.97e24), 6.4e6)


# ------------- The constant ------------------------------------

def test_gravitational_constant():
    assert gravitation.G == 6.674e-11
