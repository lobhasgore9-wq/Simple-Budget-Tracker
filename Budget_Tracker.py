class BudgetTracker:
    def __init__(self):
        self.income = 0
        self.expenses = {}
    def add_income(self, amount):
        self.income += amount
        print(f"\n✅ Added income: ₹{amount:.2f}")
    def add_expense(self, amount, category="General"):
        if category in self.expenses:
            self.expenses[category] += amount
        else:
            self.expenses[category] = amount
        print(f"\n❌ Added expense: ₹{amount:.2f} under {category}")
    def show_balance(self):
        total_expenses = sum(self.expenses.values())
        balance = self.income - total_expenses
        print(f"\n💰 Current Balance: ₹{balance:.2f}")
        if balance > 0:
            print("🎉 Great job! You’re saving money!")
        elif balance == 0:
            print("😅 You broke even.")
        else:
            print("⚠️ Warning! You are overspending!")
    def show_summary(self):
        print("\n------ 📊 Budget Summary ------")
        print(f"💵 Total Income: ₹{self.income:.2f}")
        print("📉 Expenses by category:")
        if not self.expenses:
            print("   No expenses recorded yet.")
        else:
            for category, amount in self.expenses.items():
                print(f"   - {category}: ₹{amount:.2f}")
        self.show_balance()
        print("----------------------------\n")
tracker = BudgetTracker()
while True:
    print("\nChoose an option:")
    print("1. Add Income")
    print("2. Add Expense")
    print("3. Show Balance")
    print("4. Show Summary")
    print("5. Exit")
    choice = input("Enter your choice (1-5): ")
    if choice == '1':
        amount = float(input("Enter income amount (₹): "))
        tracker.add_income(amount)
    elif choice == '2':
        amount = float(input("Enter expense amount (₹): "))
        category = input("Enter expense category (e.g., Food, Rent, Travel): ")
        tracker.add_expense(amount, category)
    elif choice == '3':
        tracker.show_balance()
    elif choice == '4':
        tracker.show_summary()
    elif choice == '5':
        print("\n👋 Exiting Budget Tracker. Stay financially smart!")
        break
    else:
        print("⚠️ Invalid choice. Please try again.")

