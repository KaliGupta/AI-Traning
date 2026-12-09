balance = 0
account_created = False

while True:
    print("----------------------")
    print("Banking Application")
    print("----------------------")
    print("1. Create Account ")
    print("2. Deposit Money ")
    print("3. Withdraw Money ")
    print("4. Check Balance ")
    print("5. Exit ")

    choice = int(input("Enter your choice: "))

    match choice:

        case 1:
            if account_created:
                print("Account already exists")
            else:
                account_created = True
                print("Your account is created")

        case 2:
            if account_created:
                deposit_money = int(input("Deposit the money: "))
                
                if deposit_money > 0:
                    balance += deposit_money
                    print(f"Your balance is: {balance}")
                else:
                    print("Invalid deposit amount")
            else:
                print("Please create an account first")

        case 3:
            if account_created:
                withdraw_money = int(input("Enter your withdraw amount: "))

                if withdraw_money > balance:
                    print("Insufficient balance")

                elif balance - withdraw_money < 1000:
                    print("Minimum balance of ₹1000 must be maintained")

                else:
                    balance -= withdraw_money
                    print(f"Withdrawal successful")
                    print(f"Remaining balance: {balance}")
            else:
                print("Please create an account first")

        case 4:
            if account_created:
                print(f"Current balance is: {balance}")
            else:
                print("Please create an account first")

        case 5:
            print("Thank you for using Banking Application")
            break

        case _:
            print("Invalid Choice")