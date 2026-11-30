
import math
def sDisplacement():
    """Ask user to input the data needed to calculate the Displacement and return 
    the final data"""
    print("s = (u*t)+(0.5*a*t**2)")
    inputed = True
    while inputed:
        u = input("Enter u: ")
        t = input("Enter t: ")
        a = input("Enter a: ")
        try:
            u = float(u)
            t = float(t)
            a = float(a)
            s = (u*t)+(0.5*a*t**2)
            inputed = False
            break
        except:
            print("Invalid input. Please enter a valid number")
    return s

def uDisplacement():
    """Ask user to input the data needed to calculate the Initial velocity 
    Displacement and return the final data"""
    print("u = (s - 0.5 * a * t**2) / t")
    inputed = True
    while inputed:
        s = input("Enter s: ")
        t = input("Enter t: ")
        a = input("Enter a: ")
        try:
            s = float(s)
            t = float(t)
            a = float(a)
            u = (s - 0.5 * a * t**2) / t
            inputed = False
            break
        except:
            print("Invalid input. Please enter a valid number")
    return u

def aDisplacement():
    """Ask user to input the data needed to calculate the acceleration Displacement and return 
    the final data"""
    print("a = 2 * (s - u * t) / t**2")
    inputed = True
    while inputed:
        s = input("Enter s: ")
        t = input("Enter t: ")
        u = input("Enter u: ")
        try:
            s = float(s)
            t = float(t)
            u = float(u)
            a = 2 * (s - u * t) / t**2
            inputed = False
            break
        except:
            print("Invalid input. Please enter a valid number")
    return a

def tDisplacement():
    """Ask user to input the data needed to calculate the time Displacement and return 
    the final data"""
    print("t = (-u + sqrt(u**2 + 2 * a * s)) / a")
    inputed = True
    while inputed:
        s = input("Enter s: ")
        a = input("Enter a: ")
        u = input("Enter u: ")
        try:
            s = float(s)
            a = float(a)
            u = float(u)
            t = (-u + math.sqrt(u**2 + 2 * a * s)) / a
            inputed = False
            break
        except:
            print("Invalid input. Please enter a valid number")
    return t

# Combination of everything while and making the user choose what he want to do
def displacement():
    """Function to ask the user to make an input choices of the calculation they want to make,
    ask the user to make a new input if the is not beetween the choices otherwise calls the 
    appropriate function based on choice and return the returned value"""
    choices = ["1- Find straight-line Displacement",
               "2- Find Acceleration Displacement",
               "3- Find time Displacement",
               "4- Find Initial Velocity Displacement"]
   
    print("\n".join(choices))
    num_choice = input("Input the number of your choice:")
    try:
        num_choice = int(num_choice)
        match num_choice:
            case 1:
                return sDisplacement()
            case 2: 
                return aDisplacement()
            case 3:
                return tDisplacement()
            case 4:
                return uDisplacement()
            case _:
                print("Invalid Choice. Please try again")
                return displacement()
            
    except:
        print("Invalid choice. Please Try again")
        return displacement()

print("Result-> ", displacement())