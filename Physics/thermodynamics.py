import math
import Physics.kinematics as kine
def SH_Capacity():

    print("\n--- Thermal Physics ---")
    print("1. Specific Heat Capacity (c)")
    print("2. Heat Energy (Q)")
    print("3. Mass (m)")
    print("4. Temperature Change (T)")

    choice = input("Which variable are you looking for? ")

    if choice == "1":
        Q = kine.askNumber("Enter Heat Energy (J): ")
        m = kine.askNumber("Enter Mass (kg): ")
        T = kine.askNumber("Enter Temperature Change (C): ")
        c = Q / (m * T)
        print("Specific Heat Capacity =", c, "J/kg C")

    elif choice == "2":
        m = kine.askNumber(input("Enter Mass (kg): "))
        c = kine.askNumber("Enter Specific Heat Capacity: ")
        T = kine.askNumber("Enter Temperature Change (C): ")

        Q = m * c * T

        print("Heat Energy =", Q, "J")

    elif choice == "3":
        Q = kine.askNumber("Enter Heat Energy (J): ")
        c = kine.askNumber("Enter Specific Heat Capacity: ")
        T = kine.askNumber("Enter Temperature Change (C): ")

        m = Q / (c * T)
        print("Mass =", m, "kg")

    elif choice == "4":
        Q = kine.askNumber("Enter Heat Energy (J): ")
        m = kine.askNumber("Enter Mass (kg): ")
        c = kine.askNumber("Enter Specific Heat Capacity: ")

        T = Q / (m * c)

        print("Temperature Change =", T, "C")

    else:
        print("Please choose from the given options")



def Gas_Pressure():

    print("\n--- Gas Pressure ---")
    print("1. Pressure (P)")
    print("2. Force (F)")
    print("3. Area (A)")   
    choice = input("Which variable are you looking for? ")

    if choice == "1":
        F = kine.askNumber("Enter Force (N): ")
        A = kine.askNumber("Enter Area (m2): ")

        P = F / A

        print("Pressure =", P, "Pa")

    elif choice == "2":
        P = kine.askNumber("Enter Pressure (Pa): ")
        A = kine.askNumber("Enter Area (m2): ")

        F = P * A

        print("Force =", F, "N")

    elif choice == "3":
        F = kine.askNumber("Enter Force (N): ")
        P = kine.askNumber("Enter Pressure (Pa): ")   
        A = F / P

        print("Area =", A, "m2")

    else:
        print("Please choose from the given options")


# Function 3: Gas Temperature
def Gas_Temp():

    print("\n--- Gas Temperature ---")
    print("1. Temperature (T)")
    print("2. Pressure (P)")
    print("3. Volume (V)")
    print("4. Number of Moles (n)")

    choice = input("Which variable are you looking for? ")

    R = 8.314
    if choice == "1":
        P = kine.askNumber("Enter Pressure (Pa): ")
        V = kine.askNumber("Enter Volume (m3): ")
        n = kine.askNumber("Enter Number of Moles: ")

        T = (P * V) / (n * R)

        print("Temperature =", T, "K")

    elif choice == "2":
        n = kine.askNumber("Enter Number of Moles: ")
        T = kine.askNumber("Enter Temperature (K): ")
        V = kine.askNumber("Enter Volume (m3): ")

        P = (n * R * T) / V

        print("Pressure =", P, "Pa")

    elif choice == "3":
        P = kine.askNumber("Enter Pressure (Pa): ")
        n = kine.askNumber("Enter Number of Moles: ")
        T = kine.askNumber("Enter Temperature (K): ")  
        V = (n * R * T) / P

        print("Volume =", V, "m3")

    elif choice == "4":
        P = kine.askNumber("Enter Pressure (Pa): ")
        V = kine.askNumber("Enter Volume (m3): ")
        T = kine.askNumber("Enter Temperature (K): ")

        n = (P * V) / (R * T)

        print("Number of Moles =", n)

    else:
        print("Please choose from the given options")
def Heat_Energy():

    print("\n--- Heat Energy ---")
    print("1. Heat Energy (Q)")
    print("2. Mass (m)")
    print("3. Specific Heat Capacity (c)")
    print("4. Temperature Change (T)")

    choice = input("Which variable are you looking for? ")

    if choice == "1":
        m = kine.askNumber("Enter Mass (kg): ")
        c = kine.askNumber("Enter Specific Heat Capacity: ")
        T = kine.askNumber("Enter Temperature Change (C): ")

        Q = m * c * T

        print("Heat Energy =", Q, "J")

    elif choice == "2":
        Q = kine.askNumber("Enter Heat Energy (J): ")
        c = kine.askNumber("Enter Specific Heat Capacity: ")
        T = kine.askNumber("Enter Temperature Change (C): ")   
        m = Q / (c * T)

        print("Mass =", m, "kg")

    elif choice == "3":
        Q = kine.askNumber("Enter Heat Energy (J): ")
        m = kine.askNumber("Enter Mass (kg): ")
        T = kine.askNumber("Enter Temperature Change (C): ")

        c = Q / (m * T)

        print("Specific Heat Capacity =", c, "J/kg C")

    elif choice == "4":
        Q = kine.askNumber("Enter Heat Energy (J): ")
        m = kine.askNumber("Enter Mass (kg): ")
        c = kine.askNumber("Enter Specific Heat Capacity: ")

        T = Q / (m * c)
        print("Temperature Change =", T, "C")

    else:
        print("Please choose from the given options")


# Main Program
def thermodynamicsMenu():
    while True:

        print("\n===== THERMAL PHYSICS =====")
        print("1. Specific Heat Capacity")
        print("2. Gas Pressure")
        print("3. Gas Temperature")
        print("4. Heat Energy")
        print("5. Exit")

        choice = input("What would you like to calculate? ")

        if choice == "1":
            SH_Capacity()
        elif choice == "2":
            Gas_Pressure()
        elif choice == "3":
            Gas_Temp()
        elif choice == "4":
            Heat_Energy()
        elif choice == "5":
            break
        else:
            print("Please choose from the given options")
