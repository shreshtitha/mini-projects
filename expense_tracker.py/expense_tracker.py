import csv
import matplotlib.pyplot as plt
FILE_NAME = "expenses.csv"
def add_expense():
    print("\n--- Add Expense ---")
    date = input("Enter date (YYYY-MM-DD): ")
    category = input("Enter category: ")
    amount = float(input("Enter amount: "))
    note = input("Enter note: ")
    with open(FILE_NAME, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([date, category, amount, note])
    print("Expense recorded successfully!")
def analyze_expenses():
    expenses_by_category = {}
    total = 0
    selected_month = input("Enter month to analyze (YYYY-MM): ")
    budget = float(input("Enter your budget for this month: "))
    try:
        with open(FILE_NAME, "r") as f:
            reader = csv.reader(f)
            for row in reader:
                if row[0].startswith(selected_month):
                    category = row[1]
                    amount = float(row[2])
                    total += amount
                    if category not in expenses_by_category:
                        expenses_by_category[category] = 0
                    expenses_by_category[category] += amount
        print("\n💰 Total Spending:", total)
        if total > budget:
            print("⚠️ Budget exceeded!")
        else:
            print("✅ Within budget")
        print("\n📊 Category Breakdown:")
        for cat, amt in expenses_by_category.items():
            print(f"{cat} → {amt}")
        if expenses_by_category:
            top_category = max(expenses_by_category, key=expenses_by_category.get)
            print(f"\n🔥 Highest spending category: {top_category}")
            print(f"💡 Suggestion: Try reducing expenses in '{top_category}'")
        if expenses_by_category:
            plt.pie(
                expenses_by_category.values(),
                labels=expenses_by_category.keys(),
                autopct="%1.1f%%"
            )
            plt.title(f"Spending Pattern ({selected_month})")
            plt.show()
    except FileNotFoundError:
        print("No expense data found yet.")
def main_menu():
    while True:
        print("\n====== Expense Tracker ======")
        print("1. Add Expense")
        print("2. Analyze Expenses")
        print("3. Exit")
        choice = input("Select option: ")
        if choice == "1":
            add_expense()
        elif choice == "2":
            analyze_expenses()
        elif choice == "3":
            print("Goodbye 👋")
            break
        else:
            print("Invalid option. Try again.")
if __name__ == "__main__":
    main_menu()
    