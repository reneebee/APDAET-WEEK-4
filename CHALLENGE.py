balance = 1000
withdrawals = 0

for _ in range(10):  # Allow up to 10 transactions
    print("\n1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("4. Exit")
    choice = input("Choose an option: ")

    if choice == "1":
        amount = float(input("Deposit amount: "))
        balance += amount
        print("Amount deposited.")

    elif choice == "2":
        if withdrawals >= 3:
            print("Reached max withdrawals today.")
            continue
        amount = float(input("Withdraw amount: "))
        if amount <= balance:
            balance -= amount
            withdrawals += 1
            print("Amount withdrawn.")
        else:
            print("Not enough balance.")

    elif choice == "3":
        print("Balance:", balance)

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid option.")

print("Session ended.")
