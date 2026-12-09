import Physics.kinematics as kine
import Physics.gravitation as grav
import Physics.thermodynamics as therm

def main():
  """Main menu to select the choice for the physics subjects,
    Choose between Kinematics, Gravitation and Thermodynamics, 
    make calculation and print the result until the user exit the program
  """
  choices = ["1- Kinematics",
            "2- Gravitation",
            "3- Thermodynamics",
            "4- Quit"]
  while True:
    print("Make a subject choice: ")
    print("\n".join(choices))
    choice = input("Input the number of your choice: ").strip()
    if(choice == "1"):
      kine.mainKine()
    elif(choice == "2"):
      grav.gravitationMenu()
    elif(choice=="3"):
      therm.thermodynamicsMenu()
    elif(choice=="4"):
      print("Thank you for using the calculator. See you later.")
      break
    else:
      print("Invalid Choice, please try again.")
       

if __name__ == "__main__":
  main()