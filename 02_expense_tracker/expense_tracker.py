def main():
    total = 0

    print("===== Expense Tracker =====")
    print("Enter expenses one by one.")
    print("Type 'quit' to finish.\n")

    while True:
        expense = input("Enter expense: ")

        if expense.lower() == "quit":
            break

        try:
            amount = float(expense)

            if amount < 0:
                print("Expense cannot be negative.")
                continue

            total += amount
            print(f"Current Total: ₹{total:.2f}")

        except ValueError:
            print("Invalid input! Please enter a valid number.")

    print("\n===== Summary =====")
    print(f"Total Expense: ₹{total:.2f}")
    print("Thank you!")

if __name__ == "__main__":
    main()