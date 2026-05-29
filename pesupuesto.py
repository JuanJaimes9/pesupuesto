from classes import Transaction
from pyfiglet import Figlet
from tabulate import tabulate
import csv
import os



def main():
    transactions = {
        "incomes": [],
        "expenses": []
        }
    
    while True:
        clear_screen()
        menu = show_menu()

        match menu:
            case "0":
                  break
            
            case "1":
                new_income = add_income()
                transactions["incomes"].append(new_income)
                print("Income has been added")
                pause()
                
            case "2":
                new_expense = add_outcome()
                transactions["expenses"].append(new_expense)
                print("Expense has been added")
                pause()

            case "3":
                balance = show_balance(transactions)
                print(f"Your balance is: {balance}")
                pause()
            
            case "4":
                show_transactions(transactions)
                pause()
            
            case "5":
                export_transactions(transactions)
                print("Transactions have been exported")
                pause()

            case "6":
                name = input("Please, write the name of the file without extension: ")
                csv_incomes, csv_expenses = csv_import(name)
                for i in csv_incomes:
                    income = Transaction("income", float(i["amount"]), i["category"], i["note"])
                    transactions["incomes"].append(income)
                
                for j in csv_expenses:
                    expense = Transaction("expense", float(j["amount"]), j["category"], j["note"])
                    transactions["expenses"].append(expense)

                print("Your transactions has been imported")
                pause()

            case _:
                print("Unknow command")
                pause()



def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


def pause():
    input("\nPress Enter to continue...")


def show_menu():
    f = Figlet(font='slant')
    print(f.renderText('Pesupuesto'))
    print("1. Add income")
    print("2. Add expense")
    print("3. Show balance")
    print("4. Show transactions")
    print("5. Export transactions")
    print("6. Import transactions with CSV file")
    print("0. Exit")
    choice = input("Select an option: ")
    return choice


def add_income():
    return create_transaction("income")


def add_outcome():
    return create_transaction("expense")


def create_transaction(kind):
    """
    Create a transaction asking for a three inputs:
        1. amount of the transaction
        2. category
        3. note being empty string as default

    Args:
    --------------------------
    kind: str
        The type of the transacion, it can be "income" or "expense"

    Returns:
    --------------------------
    A transaction object with:
        - kind::str
            Can be "income" or "expense"
        - amount::float
            The amount or value of this trasaction
        - category::str
            If the transaction was a salary in case of income, and shops like food, debits, etc. in case of expense
        - note::str
            Optional notation for this transaction -> "" as default
    """
    amount = get_amount()
    category = input("Category: ").strip()
    note = input("Note: ").strip()
    return Transaction(kind, amount, category, note)


def get_amount():
    """
    Ask trought an input the value in float of the transaction verifying if the input

    Returns:
    ----------------------
    amount::float
        The value of the transaction


    Raises:
    ----------------------
    ValueError
        If the input is negative or equal to 0
    """
    while True:
        try:
            amount = float(input("Amount: "))
            if amount <= 0:
                raise ValueError
            return amount
        except ValueError:
            print("Amount must be a positive number")
       
    
def show_balance(transactions):
    """
    Calculate the balance between incomes and expenses

    Args:
    -------------------------------
    transactions::list
        In this list we have a objects with as key "income" and "expense", each with one amount at least

    Returns:
    -------------------------------
    dif::float
        The difference or balance doing a substracion
    """
    total_incomes = 0
    for income in transactions["incomes"]:
        total_incomes += income.amount
    
    total_expenses = 0
    for expense in transactions["expenses"]:
        total_expenses += expense.amount

    calculate = total_incomes - total_expenses
    return calculate

def show_transactions(transactions):
    """
    Show a table within the different transactions

    Args:
    ----------------------
    transactions::list
        In the transactions list, we have objects within the information about the different incomes and expenses


    Returns:
    -----------------------
    A table within all the information of the balance, taking the kind, amount, category and note as headers
    """
    if not transactions["incomes"] and not transactions["expenses"]:
        print("No transactions yet.")
        return

    table =[]

    for income in transactions["incomes"]:
        table.append([
            income.kind,
            f"${income.amount:.2f}",
            income.category,
            income.note,
        ])

    for expense in transactions["expenses"]:
        table.append([
            expense.kind,
            f"${expense.amount:.2f}",
            expense.category,
            expense.note,
        ])

    print(tabulate(
        table,
        headers=["Type", "Amount", "Category", "Note"],
        tablefmt="grid"
        ))

def export_transactions(transactions):
    """
    Export the transactions in a csv file

    Args:
    ----------------------
    transactions::list
        List of objetcs with all the information about the transactions
    
    Returns:
    ------------------------
    csv file
    """
    with open("transactions.csv", "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["type", "amount", "category", "note"])
        writer.writeheader()
        for transaction in transactions["incomes"]:
            writer.writerow({"type": transaction.kind, "amount":transaction.amount, "category":transaction.category,"note":transaction.note})
        for transaction in transactions["expenses"]:
            writer.writerow({"type": transaction.kind, "amount":transaction.amount, "category":transaction.category,"note":transaction.note})



def csv_import(name):
    csv_incomes = []
    csv_expenses = []
    with open(f"{name}.csv", "r") as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            if row["type"] == "income":
                csv_incomes.append(row)
            elif row["type"] == "expense":
                csv_expenses.append(row)
    return csv_incomes, csv_expenses
    
                
if __name__ == "__main__":
    main()
