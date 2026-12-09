import math

CANNOT_CALCULATE = "Cannot calculate with those values (division by zero or square root of a negative number)."

# ---------------- Asking data ---------------------------------------------
def askNumber(name):
    """Ask for one number and keep asking until the user types a valid one"""
    while True:
        try:
            return float(input("Enter " + name + ": "))
        except ValueError:
            print("Invalid input. Please enter a valid number")
def askTime():
    """Ask for the time until user input positive or zero time """
    t = askNumber("time")
    while t<0:
        print("Invalid Time, please try again.")
        t = askNumber("time")
    return t


# -------------------- Displacement --------------------------------------
# s = ut + 0.5at^2
def sDisplacement(u, t, a):
    """Return s = (u*t)+(0.5*a*t**2), or None if it can't be calculated"""
    try:
        return (u*t)+(0.5*a*t**2)
    except (ZeroDivisionError, ValueError, OverflowError):
        return None

def uDisplacement(s, t, a):
    """Return u = (s - 0.5 * a * t**2) / t, or None if it can't be calculated"""
    try:
        return (s - 0.5 * a * t**2) / t
    except (ZeroDivisionError, ValueError, OverflowError):
        return None

def aDisplacement(s, t, u):
    """Return a = 2 * (s - u * t) / t**2, or None if it can't be calculated"""
    try:
        return 2 * (s - u * t) / t**2
    except (ZeroDivisionError, ValueError, OverflowError):
        return None

def tDisplacement(s, a, u):
    """Return t = (-u + sqrt(u**2 + 2 * a * s)) / a, or None if it can't be calculated"""
    try:
        return (-u + math.sqrt(u**2 + 2 * a * s)) / a
    except (ZeroDivisionError, ValueError, OverflowError):
        return None
    
def displacement():
    """Displacement menu. Asks for the data, calls the right helper and returns
    the answer. Returns None if the user chooses to go back."""
    choices = ["1- Find straight-line Displacement",
               "2- Find Acceleration Displacement",
               "3- Find time Displacement",
               "4- Find Initial Velocity Displacement",
               "5- Return"]

    while True:
        print("\n".join(choices))
        choice = input("Input the number of your choice: ").strip()
        match choice:
            case "1":
                print("s = (u*t)+(0.5*a*t**2)")
                u = askNumber("u")
                t = askTime()
                a = askNumber("a")
                result = sDisplacement(u, t, a)
            case "2":
                print("a = 2 * (s - u * t) / t**2")
                s = askNumber("s")
                t = askTime()
                u = askNumber("u")
                result = aDisplacement(s, t, u)
            case "3":
                print("t = (-u + sqrt(u**2 + 2 * a * s)) / a")
                s = askNumber("s")
                a = askNumber("a")
                u = askNumber("u")
                result = tDisplacement(s, a, u)
            case "4":
                print("u = (s - 0.5 * a * t**2) / t")
                s = askNumber("s")
                t = askTime()
                a = askNumber("a")
                result = uDisplacement(s, t, a)
            case "5":
                return None
            case _:
                print("Invalid choice. Please try again")
                continue

        if result is None:
            print(CANNOT_CALCULATE)
            continue
        return result
    
# ------------------- Velocity ------------------------------------
# v = u + at
def vVelocity(u, a, t):
    """Return v = u + a * t, or None if it can't be calculated"""
    try:
        return u + a * t
    except (ZeroDivisionError, ValueError, OverflowError):
        return None

def uVelocity(v, a, t):
    """Return u = v - a * t, or None if it can't be calculated"""
    try:
        return v - a * t
    except (ZeroDivisionError, ValueError, OverflowError):
        return None

def aVelocity(v, u, t):
    """Return a = (v - u) / t, or None if it can't be calculated"""
    try:
        return (v - u) / t
    except (ZeroDivisionError, ValueError, OverflowError):
        return None

def tVelocity(v, u, a):
    """Return t = (v - u) / a, or None if it can't be calculated"""
    try:
        return (v - u) / a
    except (ZeroDivisionError, ValueError, OverflowError):
        return None

def velocity():
    """Velocity menu. Asks for the data, calls the right helper and returns
    the answer. Returns None if the user chooses to go back."""
    choices = ["1- Find Final Velocity",
               "2- Find Initial Velocity",
               "3- Find Acceleration",
               "4- Find Time",
               "5- Return"]

    while True:
        print("\n".join(choices))
        choice = input("Input the number of your choice: ").strip()
        match choice:
            case "1":
                print("v = u + a * t")
                u = askNumber("u")
                a = askNumber("a")
                t = askTime()
                result = vVelocity(u, a, t)
            case "2":
                print("u = v - a * t")
                v = askNumber("v")
                a = askNumber("a")
                t = askTime()
                result = uVelocity(v, a, t)
            case "3":
                print("a = (v - u) / t")
                v = askNumber("v")
                u = askNumber("u")
                t = askTime()
                result = aVelocity(v, u, t)
            case "4":
                print("t = (v - u) / a")
                v = askNumber("v")
                u = askNumber("u")
                a = askNumber("a")
                result = tVelocity(v, u, a)
            case "5":
                return None
            case _:
                print("Invalid choice. Please try again")
                continue

        if result is None:
            print(CANNOT_CALCULATE)
            continue
        return result


# ------------------------ Timeless ------------------------------------------
# v^2 = u^2 + 2as  (no time involved)
def vTimeless(u, a, s):
    """Return v = sqrt(u**2 + 2 * a * s), or None if it can't be calculated"""
    try:
        return math.sqrt(u**2 + 2 * a * s)
    except (ZeroDivisionError, ValueError, OverflowError):
        return None

def uTimeless(v, a, s):
    """Return u = sqrt(v**2 - 2 * a * s), or None if it can't be calculated"""
    try:
        return math.sqrt(v**2 - 2 * a * s)
    except (ZeroDivisionError, ValueError, OverflowError):
        return None

def aTimeless(v, u, s):
    """Return a = (v**2 - u**2) / (2 * s), or None if it can't be calculated"""
    try:
        return (v**2 - u**2) / (2 * s)
    except (ZeroDivisionError, ValueError, OverflowError):
        return None

def sTimeless(v, u, a):
    """Return s = (v**2 - u**2) / (2 * a), or None if it can't be calculated"""
    try:
        return (v**2 - u**2) / (2 * a)
    except (ZeroDivisionError, ValueError, OverflowError):
        return None

def timeless():
    """Timeless menu. Asks for the data, calls the right helper and returns
    the answer. Returns None if the user chooses to go back."""
    choices = ["1- Find Final Velocity",
               "2- Find Initial Velocity",
               "3- Find Acceleration",
               "4- Find Displacement",
               "5- Return"]

    while True:
        print("\n".join(choices))
        choice = input("Input the number of your choice: ").strip()
        match choice:
            case "1":
                print("v = sqrt(u**2 + 2 * a * s)")
                u = askNumber("u")
                a = askNumber("a")
                s = askNumber("s")
                result = vTimeless(u, a, s)
            case "2":
                print("u = sqrt(v**2 - 2 * a * s)")
                v = askNumber("v")
                a = askNumber("a")
                s = askNumber("s")
                result = uTimeless(v, a, s)
            case "3":
                print("a = (v**2 - u**2) / (2 * s)")
                v = askNumber("v")
                u = askNumber("u")
                s = askNumber("s")
                result = aTimeless(v, u, s)
            case "4":
                print("s = (v**2 - u**2) / (2 * a)")
                v = askNumber("v")
                u = askNumber("u")
                a = askNumber("a")
                result = sTimeless(v, u, a)
            case "5":
                return None
            case _:
                print("Invalid choice. Please try again")
                continue

        if result is None:
            print(CANNOT_CALCULATE)
            continue
        return result


# ---------------------- Main menu ----------------------------------
def mainKine():
    """Main menu. Keeps going back to the menu after each calculation
    until the user chooses Quit."""
    choices = ["1- Displacement  (s = ut + 0.5at^2)",
               "2- Velocity      (v = u + at)",
               "3- Timeless      (v^2 = u^2 + 2as)",
               "4- Return"]

    while True:
        print("\n".join(choices))
        choice = input("Input the number of your choice: ").strip()
        match choice:
            case "1":
                result = displacement()
            case "2":
                result = velocity()
            case "3":
                result = timeless()
            case "4":
                print("Goodbye")
                return
            case _:
                print("Invalid choice. Please try again")
                continue

        # result is None when the user chose "Return" in a sub-menu
        if result is not None:
            print("Result-> ", result)

mainKine()