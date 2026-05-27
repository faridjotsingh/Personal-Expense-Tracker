while True:

    print("\n1. View Expenses")
    print("2. Add Expense")
    print("3. Search Expense")
    print("4. Monthly Summary")
    print("5. Financial Summary")
    print("6. Exit")

    choice = input("\nEnter choice: ")

    # VIEW EXPENSES
    if choice == "1":

        file = open("expenses.txt", "r")

        expenses = file.readlines()

        file.close()

        for expense in expenses:

            data = expense.strip().split(",")

            print("\nCategory:", data[0])
            print("Amount:", data[1])
            print("Month:", data[2])

    # ADD EXPENSE
    elif choice == "2":

        category = input("Enter category: ")
        amount = input("Enter amount: ")
        month = input("Enter month: ")

        new_expense = category + "," + amount + "," + month + "\n"

        file = open("expenses.txt", "a")

        file.write(new_expense)

        file.close()

        print("Expense added.")

    # SEARCH EXPENSE
    elif choice == "3":

        search = input("Enter category: ")

        file = open("expenses.txt", "r")

        expenses = file.readlines()

        file.close()

        found = False

        for expense in expenses:

            data = expense.strip().split(",")

            if data[0].lower() == search.lower():

                print("\nExpense Found")
                print("Category:", data[0])
                print("Amount:", data[1])
                print("Month:", data[2])

                found = True

        if found == False:
            print("No expense found.")

    # MONTHLY SUMMARY
    elif choice == "4":

        month_name = input("Enter month: ")

        file = open("expenses.txt", "r")

        expenses = file.readlines()

        file.close()

        total = 0

        for expense in expenses:

            data = expense.strip().split(",")

            if data[2].lower() == month_name.lower():

                total = total + int(data[1])

        print("Total spending in", month_name, "=", total)

    # FINANCIAL SUMMARY
    elif choice == "5":

        file = open("expenses.txt", "r")

        expenses = file.readlines()

        file.close()

        total = 0

        highest = 0

        for expense in expenses:

            data = expense.strip().split(",")

            amount = int(data[1])

            total = total + amount

            if amount > highest:
                highest = amount

        print("\nTotal Expenses:", total)
        print("Highest Expense:", highest)

    # EXIT
    elif choice == "6":

        print("Program closed.")
        break

    else:
        print("Invalid choice.")
