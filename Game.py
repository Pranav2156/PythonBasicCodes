import random

# Display game rules
print("Welcome to Rock-Paper-Scissors:\n")
print("Winning Rules:")
print("Rock vs Paper -> Paper wins")
print("Rock vs Scissors -> Rock wins")
print("Paper vs Scissors -> Scissors wins\n")

while True:
    print("Choose an option: \n1. Rock \n2. Paper \n3. Scissors \n4.Quit") 
    ch = int(input("\nEnter your Choice:"))
    print("\nUserChoies = ", ch)
    comp_ch = random.randint(1,3)
    print("comp choice =",comp_ch)
    match ch:
        case 4:
            break

        case _:
            print("\n")
            if(ch == comp_ch):
                print("DRAW 🙂\n")
            elif(ch == 1 and comp_ch == 3):
                print("WIN 😀\n")
            elif(ch == 1 and comp_ch == 2):
                print("LOST\n 😅")
            elif(ch == 2 and comp_ch == 1):
                print("WIN\n 😀")
            elif(ch == 2 and comp_ch == 3):
                print("LOST\n 😅")
            elif(ch == 3 and comp_ch == 2):
                print("WIN\n 😀")
            elif(ch ==3 and comp_ch == 1):
                print("LOST\n 😅")

