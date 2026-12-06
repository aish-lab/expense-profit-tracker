import csv
import os
from datetime import datetime

FILE_NAME = "records.csv"

# Ensure the CSV file exists with headers
def initialize_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, mode="w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Type", "Category", "Description", "Amount"])

# Add a new income (sale) or expense entry
def add_entry(entry_type):
    date = datetime.now().strftime("%Y-%m-%d")
    category = input(f"Enter {entry_type} category (e.g., Sales, Ingredients, Packaging): ").strip()
    description = input("Enter short description: ").strip()
    
    while True:
        try:
            amount = float(input("Enter amount (₹): "))
            if amount <= 0:
                print("Amount must be greater than 0.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter a valid number.")

    with open(FILE_NAME, mode="a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, entry_type, category, description, f"{amount:.2f}"])
    
    print(f"\n[SUCCESS] {entry_type} of ₹{amount:.2f} recorded!\n")

# View all records and calculate profit/loss
def view_summary():
    if not os.path.exists(FILE_NAME):
        print("\nNo records found yet.\n")
        return

    total_income = 0.0
    total_expense = 0.0

    print("\n" + "=" * 65)
    print(f"{'Date':<12} | {'Type':<8} | {'Category':<15} | {'Amount':>10}")
    print("-" * 65)

    with open(FILE_NAME, mode="r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            amount = float(row["Amount"])
            if row["Type"] == "Income":
                total_income += amount
            elif row["Type"] == "Expense":
                total_expense += amount
            
            print(f"{row['Date']:<12} | {row['Type']:<8} | {row['Category']:<15} | ₹{amount:>9.2f}")

    net_profit = total_income - total_expense

    print("=" * 65)
    print(f"Total Sales / Income : ₹{total_income:.2f}")
    print(f"Total Expenses       : ₹{total_expense:.2f}")
    print(f"Net Profit / Loss    : ₹{net_profit:.2f}")
    print("=" * 65 + "\n")

# Main menu loop
def main():
    initialize_file()
    while True:
        print("=== Expense & Profit Tracker CLI ===")
        print("1. Add Sale / Income")
        print("2. Add Expense")
        print("3. View All Records & Profit Summary")
        print("4. Exit")
        
        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            add_entry("Income")
        elif choice == "2":
            add_entry("Expense")
        elif choice == "3":
            view_summary()
        elif choice == "4":
            print("Exiting tracker. Goodbye!")
            break
        else:
            print("\nInvalid choice. Please enter 1, 2, 3, or 4.\n")

if __name__ == "__main__":
    main()