import math
import kinematics
def SH_Capacity():

    print("\n--- Thermal Physics ---")
    print("1. Specific Heat Capacity (c)")
    print("2. Heat Energy (Q)")
    print("3. Mass (m)")
    print("4. Temperature Change (T)")

    choice = input("Which variable are you looking for? ")

    if choice == "1":
        Q = kinematics.askNumber("Enter Heat Energy (J): ")
        m = kinematics.askNumber("Enter Mass (kg): ")
        T = kinematics.askNumber("Enter Temperature Change (C): ")
        c = Q / (m * T)
        print("Specific Heat Capacity =", c, "J/kg C")

    elif choice == "2":
        m = kinematics.askNumber(input("Enter Mass (kg): "))
        c = kinematics.askNumber("Enter Specific Heat Capacity: ")
        T = kinematics.askNumber("Enter Temperature Change (C): ")

        Q = m * c * T

        print("Heat Energy =", Q, "J")

    elif choice == "3":
        Q = kinematics.askNumber("Enter Heat Energy (J): ")
        c = kinematics.askNumber("Enter Specific Heat Capacity: ")
        T = kinematics.askNumber("Enter Temperature Change (C): ")

        m = Q / (c * T)
        print("Mass =", m, "kg")

    elif choice == "4":
        Q = kinematics.askNumber("Enter Heat Energy (J): ")
        m = kinematics.askNumber("Enter Mass (kg): ")
        c = kinematics.askNumber("Enter Specific Heat Capacity: ")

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
        F = kinematics.askNumber("Enter Force (N): ")
        A = kinematics.askNumber("Enter Area (m2): ")

        P = F / A

        print("Pressure =", P, "Pa")

    elif choice == "2":
        P = kinematics.askNumber("Enter Pressure (Pa): ")
        A = kinematics.askNumber("Enter Area (m2): ")

        F = P * A

        print("Force =", F, "N")

    elif choice == "3":
        F = kinematics.askNumber("Enter Force (N): ")
        P = kinematics.askNumber("Enter Pressure (Pa): ")   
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
        P = kinematics.askNumber("Enter Pressure (Pa): ")
        V = kinematics.askNumber("Enter Volume (m3): ")
        n = kinematics.askNumber("Enter Number of Moles: ")

        T = (P * V) / (n * R)

        print("Temperature =", T, "K")

    elif choice == "2":
        n = kinematics.askNumber("Enter Number of Moles: ")
        T = kinematics.askNumber("Enter Temperature (K): ")
        V = kinematics.askNumber("Enter Volume (m3): ")

        P = (n * R * T) / V

        print("Pressure =", P, "Pa")

    elif choice == "3":
        P = kinematics.askNumber("Enter Pressure (Pa): ")
        n = kinematics.askNumber("Enter Number of Moles: ")
        T = kinematics.askNumber("Enter Temperature (K): ")  
        V = (n * R * T) / P

        print("Volume =", V, "m3")

    elif choice == "4":
        P = kinematics.askNumber("Enter Pressure (Pa): ")
        V = kinematics.askNumber("Enter Volume (m3): ")
        T = kinematics.askNumber("Enter Temperature (K): ")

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
        m = kinematics.askNumber("Enter Mass (kg): ")
        c = kinematics.askNumber("Enter Specific Heat Capacity: ")
        T = kinematics.askNumber("Enter Temperature Change (C): ")

        Q = m * c * T

        print("Heat Energy =", Q, "J")

    elif choice == "2":
        Q = kinematics.askNumber("Enter Heat Energy (J): ")
        c = kinematics.askNumber("Enter Specific Heat Capacity: ")
        T = kinematics.askNumber("Enter Temperature Change (C): ")   
        m = Q / (c * T)

        print("Mass =", m, "kg")

    elif choice == "3":
        Q = kinematics.askNumber("Enter Heat Energy (J): ")
        m = kinematics.askNumber("Enter Mass (kg): ")
        T = kinematics.askNumber("Enter Temperature Change (C): ")

        c = Q / (m * T)

        print("Specific Heat Capacity =", c, "J/kg C")

    elif choice == "4":
        Q = kinematics.askNumber("Enter Heat Energy (J): ")
        m = kinematics.askNumber("Enter Mass (kg): ")
        c = kinematics.askNumber("Enter Specific Heat Capacity: ")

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
            print("Thanks for using the calculator!")
            break
        else:
            print("Please choose from the given options")
