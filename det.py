expenses = []

while True:
    print("\n---DAILY EXPENSE TRACKER---")
    print("1. Add Expense")
    print("2. View Total Expense")
    print("3. View All Expense")
    print("4 Exit")

    choice = input("Choose option: ")

    if choice == "1":
        amount = float(input("Enter expense amout"))
        expenses.append(amount)
        print("Expense added successfully")

    elif choice == "2":
        print("Total Expense: ",sum(expenses))

    elif choice == "3":
        print("Expenses: ",expenses)

    elif choice == "4":
        print("program closed")
        break

    else:
        print("Invalid Choice")            