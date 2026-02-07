categories = {
    "1" : "Food",
    "2" : "Travel",
    "3" : "Clothes",
    "4" : "Miscellaneous"
    }

def add_expense(expenses):
    desc = input("Enter description: ").strip()
    if not desc:
        print("Description cannot be empty.\n")
        return

    amt_str = input("Enter amount: ").strip()
    try:
        amount = float(amt_str)
    except ValueError:
        print("Invalid amount. Please enter a number.\n")
        return
    
    while True:
        print("===== CATEGORIES =====")
        for k,v in categories.items():
            print(f"{k}. {v}")
        choice = input("Choose category: ").strip()
        if choice in categories:
            category = categories[choice]
            break
        else:
            print("Invalid category. Try again.\n")

    expense = {"description": desc, "amount": amount, "category": category}
    expenses.append(expense)
    print("Expense added successfully!\n")


def view_expenses(expenses):
    if not expenses:
        print("No expenses found\n")
        return
    print("\nAll expenses:")
    for i, exp in enumerate(expenses, start=1):
        print(f"{i}. {exp['description']} - ₹{exp['amount']:.2f} [{exp['category']}]")
    print()


def view_total(expenses):
    total = sum(exp['amount'] for exp in expenses)
    print(f"Total Expense: ₹{total:.2f}\n")


def save_to_file(expenses, filename="expenses.txt"):
    with open(filename, "w") as file:
        for exp in expenses:
            file.write(f"{exp['description']},{exp['amount']},{exp['category']}\n")
    print("Expenses saved!\n")


def load_from_file(filename="expenses.txt"):
    expenses = []
    try:
        with open(filename, "r") as file:
            for line in file:
                parts = line.strip().split(',',2)
                if len(parts) != 3:
                    continue
                desc, amount_str, category = parts
                expenses.append({
                    "description": desc,
                    "amount": float(amount_str),
                    "category": category
                    })
    except FileNotFoundError:
        pass
    return expenses


def delete_expense(expenses, filename="expenses.txt"):
    """Delete an expense by number, validate input, confirm, and save immediately."""
    if not expenses:
        print("No expenses to delete.\n")
        return

    view_expenses(expenses)

    num_str = input("Enter expense number to delete (or 'c' to cancel): ").strip()
    if num_str.lower() == 'c':
        print("Delete cancelled.\n")
        return

    if not num_str.isdigit():
        print("Please enter a valid integer number.\n")
        return

    num = int(num_str)
    index = num - 1
    if 0 <= index < len(expenses):
        removed = expenses[index]
        confirm = input(f"Confirm delete '{removed['description']}' ₹{removed['amount']:.2f}? (yes/no): ").strip().lower()
        if confirm == 'y':
            expenses.pop(index)
            save_to_file(expenses, filename)
            print(f"Deleted and saved: {removed['description']} - ₹{removed['amount']:.2f}\n")
        else:
            print("Delete cancelled.\n")
    else:
        print("Invalid number\n")


def category_wise_total(expenses):
    if not expenses:
        print("No expenses found\n")
        return
    
    totals = {}
    for exp in expenses:
        cat = exp['category']
        amt = exp['amount']

        if cat in totals:
            totals[cat] += amt
        else:
            totals[cat] = amt

    print("\nCategory-wise Total:")
    for cat,total in totals.items():
        print(f"{cat} : {total:.2f}")
    print()


def view_by_category(expenses):
    if not expenses:
        print("No expenses found\n")
        return


    print("=====CATEGORIES=====")
    for k,v in categories.items():
        print(f"{k}. {v}")

    choice = input("Choose category: ").strip()
    if choice not in categories:
        print("Invalid category\n")
        return
    
    selected = categories[choice]
    found = False

    print(f"\nExpenses in {selected}:")
    count = 1
    for i,exp in enumerate(expenses,start=1):
        if exp['category'] == selected:
            print(f"{count}. {exp['description']} - ₹{exp['amount']:.2f}")
            count += 1
            found = True

    if not found:
        print("No expenses in this category\n")

    print()


def main():
    expenses = load_from_file()
    while True:
        print("===== Expense Tracker =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. View Total")
        print("4. Save & Exit")
        print("5. Delete Expense")
        print("6. Exit without saving")
        print("7. Category-wise Total")
        print("8. View Expenses by Category")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            view_total(expenses)
        elif choice == "4":
            save_to_file(expenses)
            print("Exiting. Goodbye!\n")
            break
        elif choice == "5":
            delete_expense(expenses)   # uses default filename
        elif choice == "6":
            confirm = input("Exit without saving? (y/n): ").strip().lower()
            if confirm in ("y", "yes"):
                print("Exiting without saving.\n")
                break
            else:
                print("Continue.\n")
        elif choice == "7":
            category_wise_total(expenses)
        elif choice == "8":
            view_by_category(expenses)
        else:
            print("Invalid choice\n")


if __name__ == "__main__":
    main()
