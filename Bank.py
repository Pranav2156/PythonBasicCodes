Balance = 10000


while True:
    choise = input("Enter 'd for deposit','w for withdraw','s to show Balance':")
    if choise == "e":
        break
    else:
        match choise:
            case "d":
                deposit = int(input("Enter Amount to deposit:"))
                Balance = Balance + deposit
                print("Balance is", Balance)
            case "w":
                withdraw = int(input("Enter Amount to withdraw:"))
                if withdraw > Balance:
                    print("Low Balance")
                else:
                    Balance = Balance - withdraw
                    print("Balance is:", Balance)
            case "s":
                print("Balance is:", Balance)
            case _:
                print("Unknown Operation")
                break
