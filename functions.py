def deposit():
    deposit = int(input("Enter Amount to deposit:"))
    global Balance
    Balance = Balance + deposit
    print("Balance is", Balance)


def withdraw():
    global Balance
    withdraw = int(input("Enter Amount to withdraw:"))
    if withdraw > Balance:
        print("Low Balance")
    else:
        Balance = Balance - withdraw
        print("Balance is:", Balance)


def ShowBalance(Balance):
    print("Balance is:", Balance)


Balance = 10000
while True:
    choise = input(
        "Enter 'd for deposit','w for withdraw','s to show Balance',e to exit:"
    )
    try:
        match choise:
            case "d":
                deposit()
            case "w":
                withdraw()
            case "s":
                ShowBalance(Balance)
            case "e":
                break
            case _:
                print("Unknown Operation")
    except ValueError:
        print("Enter a Numerical Value")
