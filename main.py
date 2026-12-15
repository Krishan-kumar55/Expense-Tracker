
# =================================
#       EXPENSE TRACKER PROJECT
# =================================

# List to store all expenses
expenses = []

# Tuple for fixed categories
categories = ("Food", "Travel", "Shopping",
              "Bills", "Entertainment", "Other")


# Main program loop
while True:

    print("\n========== EXPENSE TRACKER ==========")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. Calculate Total Expenses")
    print("4. Search Expense by Category")
    print("5. Find Highest Expense")
    print("6. View Unique Categories")
    print("7. Exit")

    choice = input("\nEnter your choice: ")

    # 1. ADD EXPENSE
    if choice == "1":

        date = input("Enter date: ")

        print("\nAvailable Categories:", categories)
        category = input("Enter category: ").title()

        if category not in categories:
            print("Invalid category!")
            continue

        try:
            amount = float(input("Enter amount: "))

            if amount <= 0:
                print("Amount must be greater than zero!")
                continue

        except ValueError:
            print("Please enter a valid number!")
            continue

        description = input("Enter description: ")

        # Dictionary to store one expense
        expense = {
            "date": date,
            "category": category,
            "amount": amount,
            "description": description
        }

        # Add dictionary to list
        expenses.append(expense)

        print("Expense added successfully!")

    # 2. VIEW ALL EXPENSES
    elif choice == "2":

        if len(expenses) == 0:
            print("No expenses found!")

        else:
            print("\n========== ALL EXPENSES ==========")

            for expense in expenses:
                print("Date:", expense["date"])
                print("Category:", expense["category"])
                print("Amount: ₹", expense["amount"])
                print("Description:", expense["description"])
                print("--------------------------------")

    # 3. CALCULATE TOTAL EXPENSES
    elif choice == "3":

        total = 0

        for expense in expenses:
            total += expense["amount"]

        print("Total Expenses: ₹", total)

    # 4. SEARCH EXPENSE BY CATEGORY
    elif choice == "4":

        search = input("Enter category to search: ").title()

        found = False

        for expense in expenses:

            if expense["category"] == search:

                print("\nDate:", expense["date"])
                print("Category:", expense["category"])
                print("Amount: ₹", expense["amount"])
                print("Description:", expense["description"])

                found = True

        if not found:
            print("No expense found in this category!")

    # 5. FIND HIGHEST EXPENSE
    elif choice == "5":

        if len(expenses) == 0:
            print("No expenses available!")

        else:
            highest = expenses[0]

            for expense in expenses:

                if expense["amount"] > highest["amount"]:
                    highest = expense

            print("\nHighest Expense Details:")
            print("Category:", highest["category"])
            print("Amount: ₹", highest["amount"])
            print("Description:", highest["description"])

    # 6. VIEW UNIQUE CATEGORIES
    elif choice == "6":

        unique_categories = set()

        for expense in expenses:
            unique_categories.add(expense["category"])

        print("Unique Categories:", unique_categories)

    # 7. EXIT
    elif choice == "7":

        print("Thank you for using Expense Tracker!")
        break

    else:
        print("Invalid choice! Please select 1 to 7.")


# =================================
#           FILE HANDLING
# =================================

# Save expenses to a file before program ends
with open("expenses.txt", "w") as file:

    for expense in expenses:

        file.write(
            f'{expense["date"]},'
            f'{expense["category"]},'
            f'{expense["amount"]},'
            f'{expense["description"]}\n'
        )

print("Expenses saved to file successfully!")
