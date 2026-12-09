import math

# gravitational constant is used by all functions in this module, so it is defined here at the top.
G = 6.674e-11  # gravitational constant, N m^2 / kg^2


# ==============================================================================
# Calculation functions that only calculate and return a value
# nothing is typed or printed, so they can be tested with plain asserts
# The name says what is found, then the formula: fForce finds F in the force formula
# For the energy formula the energy is the SIZE |E| when it is a known value
# ==============================================================================

# Force: F = G*m1*m2 / r**2
def fForce(m1, m2, r):
    return G * m1 * m2 / r ** 2

def m1Force(F, m2, r):
    return F * r ** 2 / (G * m2)

def m2Force(F, m1, r):
    return F * r ** 2 / (G * m1)

def rForce(F, m1, m2):
    return math.sqrt(G * m1 * m2 / F)


# Acceleration: g = G*m1 / r**2
def gAcc(m1, r):
    return G * m1 / r ** 2

def m1Acc(g, r):
    return g * r ** 2 / G

def rAcc(g, m1):
    return math.sqrt(G * m1 / g)


# Potential energy: E = -G*m1*m2 / r
def ePotential(m1, m2, r):
    return -G * m1 * m2 / r

def m1Potential(E, m2, r):
    return E * r / (G * m2)

def m2Potential(E, m1, r):
    return E * r / (G * m1)

def rPotential(E, m1, m2):
    return G * m1 * m2 / E


# Orbital velocity: v = sqrt(G*m1 / r)
def vOrbital(m1, r):
    return math.sqrt(G * m1 / r)

def m1Orbital(v, r):
    return v ** 2 * r / G

def rOrbital(v, m1):
    return G * m1 / v ** 2



# ==============================================================================
# 1. Newton's law of universal gravitation: F = G*m1*m2 / r**2
#===============================================================================
def gravForce(m1=None, m2=None, r=None, F=None):
    """Ask which variable of F = G*m1*m2 / r**2 to find, ask for the other values,
    and return the answer."""
    print("\nF = G*m1*m2 / r**2")
    print("1- Find force F")
    print("2- Find mass m1")
    print("3- Find mass m2")
    print("4- Find distance r")
    print("0- Go back")


    # placeholders: the variable we solve for is replaced by the answer below
    # Ask until the user types one of the valid choices then break once the user has entered valid answer.
    while True:
        choice = input("Input the number of your choice: ")
        if choice == "0" or choice == "1" or choice == "2" or choice == "3" or choice == "4":
            break
        print("Invalid choice. Please enter 0, 1, 2, 3 or 4.")

    # going back: nothing was calculated, so return None and the menu is shown again.
    if choice == "0":
        return None


    # starting values for m1, m2, r, F. All are set to 1.0 as a harmless placeholder.
    # the variable we are solving for is never typed in, so it would not exist.
    # when the check `F > 0 and m1 > 0 ...` below runs, comparing a missing value (None) with 0 would crash with a TypeError.
    m1 = m2 = r = F = 1.0


    while True:
        # try/except prevents ValueError if the user types a non-number.
        try:
            if choice != "1":
                F = float(input("Enter F (N): "))
            if choice != "2":
                m1 = float(input("Enter m1 (kg): "))
            if choice != "3":
                m2 = float(input("Enter m2 (kg): "))
            if choice != "4":
                r = float(input("Enter r (m): "))
        except ValueError:
            print("Invalid input. Please enter a number, for example 5.97e24")
            continue

        # check that all values are greater than 0. If not, print a message and ask again.
        if not (F > 0 and m1 > 0 and m2 > 0 and r > 0):
            print("All values must be greater than 0. Please try again.")
            continue
        break

    if choice == "1":
        answer = fForce(m1, m2, r)
        print(f"F = {answer:.4g} N")
    elif choice == "2":
        answer = m1Force(F, m2, r)
        print(f"m1 = {answer:.4g} kg")
    elif choice == "3":
        answer = m2Force(F, m1, r)
        print(f"m2 = {answer:.4g} kg")
    else:
        answer = rForce(F, m1, m2)
        print(f"r = {answer:.4g} m")
    return answer



# ==============================================================================
# 2. Gravitational acceleration: g = G*m1 / r**2
# ==============================================================================
def gravAcc(m1=None, r=None, g=None):
    """Ask which variable of g = G*m1 / r**2 to find, ask for the other values,
    and return the answer."""
    print("\ng = G*m1 / r**2")
    print("1- Find acceleration g")
    print("2- Find mass m1")
    print("3- Find distance r")
    print("0- Go back")
    while True:
        choice = input("Input the number of your choice: ")
        if choice == "0" or choice == "1" or choice == "2" or choice == "3":
            break
        print("Invalid choice. Please enter 0, 1, 2 or 3.")

    # going back: nothing was calculated, so return None and the menu is shown again.
    if choice == "0":
        return None

    # placeholders: the variable we solve for is replaced by the answer below
    m1 = r = g = 1.0
    while True:
        # try/except prevents ValueError if the user types a non-number.
        try:
            if choice != "1":
                g = float(input("Enter g (m/s^2): "))
            if choice != "2":
                m1 = float(input("Enter m1 (kg): "))
            if choice != "3":
                r = float(input("Enter r (m): "))
        except ValueError:
            print("Invalid input. Please enter a number, for example 5.97e24")
            continue
        # check that all values are greater than 0. If not, print a message and ask again.
        if not (g > 0 and m1 > 0 and r > 0):
            print("All values must be greater than 0. Please try again.")
            continue
        break

    if choice == "1":
        answer = gAcc(m1, r)
        print(f"g = {answer:.4g} m/s^2")
    elif choice == "2":
        answer = m1Acc(g, r)
        print(f"m1 = {answer:.4g} kg")
    else:
        answer = rAcc(g, m1)
        print(f"r = {answer:.4g} m")
    return answer



# ==============================================================================
# 3. Gravitational potential energy: E = -G*m1*m2 / r
# ==============================================================================
def gravPotential(m1=None, m2=None, r=None, E=None):
    """Ask which variable of E = -G*m1*m2 / r to find, ask for the other values,
    and return the answer. E is negative; the user types its size and the
    minus sign is added by the program."""
    print("\nE = -G*m1*m2 / r")
    print("1- Find energy E")
    print("2- Find mass m1")
    print("3- Find mass m2")
    print("4- Find distance r")
    print("0- Go back")
    while True:
        choice = input("Input the number of your choice: ")
        if choice == "0" or choice == "1" or choice == "2" or choice == "3" or choice == "4":
            break
        print("Invalid choice. Please enter 0, 1, 2, 3 or 4.")

    # going back: nothing was calculated, so return None and the menu is shown again.
    if choice == "0":
        return None

    # placeholders: the variable we solve for is replaced by the answer below
    # ask user to type positive value for it to pass the check 
    m1 = m2 = r = E = 1.0  # E here means the size |E|
    while True:
        # try/except prevents ValueError if the user types a non-number.
        try:
            if choice != "1":
                E = float(input("Enter the size of E, without the minus sign (J): "))
            if choice != "2":
                m1 = float(input("Enter m1 (kg): "))
            if choice != "3":
                m2 = float(input("Enter m2 (kg): "))
            if choice != "4":
                r = float(input("Enter r (m): "))
        except ValueError:
            print("Invalid input. Please enter a number, for example 5.97e24")
            continue
        if not (E > 0 and m1 > 0 and m2 > 0 and r > 0):
            print("All values must be greater than 0. Please try again.")
            continue
        break

    if choice == "1":
        answer = ePotential(m1, m2, r)
        print(f"E = {answer:.4g} J")
    elif choice == "2":
        answer = m1Potential(E, m2, r)
        print(f"m1 = {answer:.4g} kg")
    elif choice == "3":
        answer = m2Potential(E, m1, r)
        print(f"m2 = {answer:.4g} kg")
    else:
        answer = rPotential(E, m1, m2)
        print(f"r = {answer:.4g} m")
    return answer



# ==============================================================================
# 4. Orbital velocity: v = sqrt(G*m1 / r)
# ==============================================================================
def velOrbital(m1=None, r=None, v=None):
    """Ask which variable of v = sqrt(G*m1 / r) to find, ask for the other values,
    and return the answer."""
    print("\nv = sqrt(G*m1 / r)")
    print("1- Find orbital speed v")
    print("2- Find mass m1")
    print("3- Find orbital radius r")
    print("0- Go back")
    while True:
        choice = input("Input the number of your choice: ")
        if choice == "0" or choice == "1" or choice == "2" or choice == "3":
            break
        print("Invalid choice. Please enter 0, 1, 2 or 3.")

    # going back: nothing was calculated, so return None and the menu is shown again.
    if choice == "0":
        return None

    # placeholders: the variable we solve for is replaced by the answer below
    m1 = r = v = 1.0
    while True:
        try:
            # try/except prevents ValueError if the user types a non-number.
            if choice != "1":
                v = float(input("Enter v (m/s): "))
            if choice != "2":
                m1 = float(input("Enter m1 (kg): "))
            if choice != "3":
                r = float(input("Enter r (m): "))
        except ValueError:
            print("Invalid input. Please enter a number, for example 5.97e24")
            continue
        if not (v > 0 and m1 > 0 and r > 0):
            print("All values must be greater than 0. Please try again.")
            continue
        break

    if choice == "1":
        answer = vOrbital(m1, r)
        print(f"v = {answer:.4g} m/s")
    elif choice == "2":
        answer = m1Orbital(v, r)
        print(f"m1 = {answer:.4g} kg")
    else:
        answer = rOrbital(v, m1)
        print(f"r = {answer:.4g} m")
    return answer



# ==============================================================================
# Gravitation menu: shows the four formulas until the user goes back
# ==============================================================================
def gravitationMenu():
    """Show the gravitation formulas, run the one chosen, and show the menu
    again until the user chooses 0 to go back."""
    while True:
        print("\nGravitation formulas:")
        print("1) Force")
        print("2) Acceleration")
        print("3) Potential energy")
        print("4) Orbital velocity")
        print("0) Back")
        pick = input("Your choice: ").strip()
        if pick == "0":
            break
        elif pick == "1":
            gravForce()
        elif pick == "2":
            gravAcc()
        elif pick == "3":
            gravPotential()
        elif pick == "4":
            velOrbital()
        else:
            print("Invalid choice. Please choose from 0 to 4.")
