# Expense Tracker Application
# DecodeLabs Project 2
# Author: Kanishka Jain

expenses = []
total_spent = 0

while True:
    print("\n" + "=" * 35)
    print("       EXPENSE TRACKER")
    print("=" * 35)
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. View Total Spent")
    print("4. Exit")

    choice = input("\nEnter your choice (1-4): ")

    if choice == "1":
        try:
            amount = float(input("Enter expense amount (₹): "))
            expenses.append(amount)
            total_spent += amount
            print(f"₹{amount:.2f} added successfully!")
        except ValueError:
            print("Please enter a valid amount.")

    elif choice == "2":
        if len(expenses) == 0:
            print("No expenses recorded yet.")
        else:
            print("\nExpense History:")
            for i, expense in enumerate(expenses, start=1):
                print(f"{i}. ₹{expense:.2f}")

    elif choice == "3":
        print(f"\nTotal Amount Spent: ₹{total_spent:.2f}")

    elif choice == "4":
        print("\nThank you for using Expense Tracker!")
        print(f"Final Total Spent: ₹{total_spent:.2f}")
        break

    else:
        print("Invalid choice! Please select 1-4.")