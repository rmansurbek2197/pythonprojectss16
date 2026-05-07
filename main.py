class ExpenseTracker:
    def __init__(self):
        self.expenses = []
        self.income = 0

    def add_expense(self, amount, category):
        self.expenses.append({"amount": amount, "category": category})

    def add_income(self, amount):
        self.income += amount

    def get_total_expenses(self):
        return sum(expense["amount"] for expense in self.expenses)

    def get_expenses_by_category(self, category):
        return [expense for expense in self.expenses if expense["category"] == category]

    def get_balance(self):
        return self.income - self.get_total_expenses()

def main():
    tracker = ExpenseTracker()
    while True:
        print("1. Add expense")
        print("2. Add income")
        print("3. Get total expenses")
        print("4. Get expenses by category")
        print("5. Get balance")
        print("6. Exit")
        choice = input("Choose an option: ")
        if choice == "1":
            amount = float(input("Enter amount: "))
            category = input("Enter category: ")
            tracker.add_expense(amount, category)
        elif choice == "2":
            amount = float(input("Enter amount: "))
            tracker.add_income(amount)
        elif choice == "3":
            print(tracker.get_total_expenses())
        elif choice == "4":
            category = input("Enter category: ")
            print(tracker.get_expenses_by_category(category))
        elif choice == "5":
            print(tracker.get_balance())
        elif choice == "6":
            break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()