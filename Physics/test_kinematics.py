import kinematics

# ------------- Displacement ----------------------------------

def test_sDisplacement():                           # (u, t, a)
    assert kinematics.sDisplacement(0, 2, 10) == 20
    assert kinematics.sDisplacement(5, 2, 0) == 10
    assert kinematics.sDisplacement(3, 4, 2) == 28
    assert kinematics.sDisplacement(10, 1, -4) == 8


def test_uDisplacement():                           # (s, t, a)
    assert kinematics.uDisplacement(20, 2, 10) == 0
    assert kinematics.uDisplacement(10, 2, 0) == 5
    assert kinematics.uDisplacement(28, 4, 2) == 3
    assert kinematics.uDisplacement(8, 1, -4) == 10


def test_aDisplacement():                           # (s, t, u)
    assert kinematics.aDisplacement(20, 2, 0) == 10
    assert kinematics.aDisplacement(10, 2, 5) == 0
    assert kinematics.aDisplacement(28, 4, 3) == 2
    assert kinematics.aDisplacement(8, 1, 10) == -4


def test_tDisplacement():                           # (s, a, u)
    assert kinematics.tDisplacement(20, 10, 0) == 2
    assert kinematics.tDisplacement(45, 10, 0) == 3
    assert kinematics.tDisplacement(28, 2, 3) == 4
    assert kinematics.tDisplacement(8, -4, 10) == 1


# ------------------ Velocity --------------------------------

def test_vVelocity():                               # (u, a, t)
    assert kinematics.vVelocity(0, 10, 2) == 20
    assert kinematics.vVelocity(5, 0, 2) == 5
    assert kinematics.vVelocity(3, 2, 4) == 11
    assert kinematics.vVelocity(10, -4, 1) == 6


def test_uVelocity():                               # (v, a, t)
    assert kinematics.uVelocity(20, 10, 2) == 0
    assert kinematics.uVelocity(5, 0, 2) == 5
    assert kinematics.uVelocity(11, 2, 4) == 3
    assert kinematics.uVelocity(6, -4, 1) == 10


def test_aVelocity():                               # (v, u, t)
    assert kinematics.aVelocity(20, 0, 2) == 10
    assert kinematics.aVelocity(5, 5, 2) == 0
    assert kinematics.aVelocity(11, 3, 4) == 2
    assert kinematics.aVelocity(6, 10, 1) == -4


def test_tVelocity():                               # (v, u, a)
    assert kinematics.tVelocity(20, 0, 10) == 2
    assert kinematics.tVelocity(11, 3, 2) == 4
    assert kinematics.tVelocity(6, 10, -4) == 1


# -------------- Timeless --------------------

def test_vTimeless():                               # (u, a, s)
    assert kinematics.vTimeless(0, 10, 20) == 20
    assert kinematics.vTimeless(5, 0, 10) == 5
    assert kinematics.vTimeless(3, 2, 28) == 11
    assert kinematics.vTimeless(10, -4, 8) == 6


def test_uTimeless():                               # (v, a, s)
    assert kinematics.uTimeless(20, 10, 20) == 0
    assert kinematics.uTimeless(11, 2, 28) == 3
    assert kinematics.uTimeless(6, -4, 8) == 10


def test_aTimeless():                               # (v, u, s)
    assert kinematics.aTimeless(20, 0, 20) == 10
    assert kinematics.aTimeless(5, 5, 10) == 0
    assert kinematics.aTimeless(11, 3, 28) == 2
    assert kinematics.aTimeless(6, 10, 8) == -4


def test_sTimeless():                               # (v, u, a)
    assert kinematics.sTimeless(20, 0, 10) == 20
    assert kinematics.sTimeless(11, 3, 2) == 28
    assert kinematics.sTimeless(6, 10, -4) == 8


# ---------------- Wrong numbers give None -------------------
# When the numbers can't be used, the helper returns None.

def test_dividing_by_zero_gives_None():
    assert kinematics.uDisplacement(20, 0, 10) is None      # t = 0
    assert kinematics.aDisplacement(20, 0, 5) is None       # t = 0
    assert kinematics.tDisplacement(20, 0, 5) is None       # a = 0
    assert kinematics.aVelocity(20, 0, 0) is None           # t = 0
    assert kinematics.tVelocity(20, 0, 0) is None           # a = 0
    assert kinematics.aTimeless(20, 0, 0) is None           # s = 0
    assert kinematics.sTimeless(20, 0, 0) is None           # a = 0


def test_square_root_of_negative_gives_None():
    assert kinematics.vTimeless(0, -1, 5) is None
    assert kinematics.uTimeless(1, 4, 24) is None
    assert kinematics.tDisplacement(10, -5, 1) is None


# ------------- Message shown on None ---------------------------
# When a helper gives None, the menus show this message.

def test_cannot_calculate_message():
    assert kinematics.CANNOT_CALCULATE == (
        "Cannot calculate with those values "
        "(division by zero or square root of a negative number)."
    )