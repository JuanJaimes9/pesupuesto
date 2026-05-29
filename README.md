# PESUPUESTO

#### Video Demo:  [https://youtu.be/skj5wbWLIWc]

#### Description:

Pesupuesto is a command-line budget tracker written in Python. The program lets users register incomes and expenses, calculate their current balance, display transactions in a formatted table, and export the current data to a CSV file.

The project was built as a simple final project for CS50P. Its goal is not to be a complete finance application, but to provide a clear and usable base for a personal budgeting tool. The program focuses on input validation, object-oriented programming, file export, and readable terminal output.

When the program starts, it displays an ASCII-art title and a menu with the available actions. The user can add an income, add an expense, show the balance, show all transactions, export transactions, or exit the program. The terminal is cleared before showing the menu again, and the program waits for the user to press Enter after each action so the output remains readable.

## Features

- Add income transactions.
- Add expense transactions.
- Validate that transaction amounts are positive numbers.
- Store transactions during the program session.
- Calculate balance as total income minus total expenses.
- Display transactions using a table format.
- Export transactions to `transactions.csv`.
- Import transactions for CSV file
- Clear the terminal between menu actions for a cleaner user experience.
- Test core project logic with `pytest`.

## Project Structure

```text
PESOpuesto/
|-- classes.py
|-- pesupuesto.py
|-- test_pesupuesto.py
|-- requirements.txt
|-- transactions.csv
`-- README.md
```

## Files

`pesupuesto.py`

This is the main program file. It contains the menu, input flow, transaction creation, balance calculation, transaction display, and CSV export logic.

Important functions:

- `main()` runs the menu loop.
- `show_menu()` prints the terminal menu and returns the selected option.
- `add_income()` creates an income transaction.
- `add_outcome()` creates an expense transaction.
- `create_transaction(kind)` asks for amount, category, and note, then returns a `Transaction` object.
- `get_amount()` validates and returns a positive number.
- `show_balance(transactions)` calculates income minus expenses.
- `show_transactions(transactions)` displays transactions with `tabulate`.
- `export_transactions(transactions)` writes the current transactions to a CSV file.
- `csv_import(name)` takes transactions from CSV file and import them.
- `clear_screen()` clears the terminal using the correct command for the operating system.
- `pause()` waits for the user to press Enter before returning to the menu.

`classes.py`

This file contains the `Transaction` class. A transaction stores four values:

- `kind`: income or expense.
- `amount`: transaction amount.
- `category`: transaction category.
- `note`: optional note.

The class uses properties to expose the transaction data in a controlled way.

`test_pesupuesto.py`

This file contains tests for the main logic. The tests check balance calculation, transaction string representation, transaction creation, and amount validation.

`requirements.txt`

This file lists the external packages needed to run the project.

## How to Run

First, install the dependencies:

```bash
python -m pip install -r requirements.txt
```

Then run the program:

```bash
python pesupuesto.py
```

The program will show this menu:

```text
1. Add income
2. Add expense
3. Show balance
4. Show transactions
5. Export transactions
0. Exit
```

After each action, the program pauses with:

```text
Press Enter to continue...
```

Then it clears the terminal and shows the menu again.

## Example Usage

Example income:

```text
Amount: 1000
Category: Salary
Note: Monthly payment
```

Example expense:

```text
Amount: 250
Category: Rent
Note: May rent
```

After adding transactions, the user can select `Show balance` to see the current balance.

The user can also select `Show transactions` to display a table with all registered incomes and expenses.

## How to Test

Run:

```bash
pytest test_pesupuesto.py
```

Current tested areas:

- Balance calculation.
- Transaction string formatting.
- Transaction creation using mocked input.
- Positive amount validation.

## Design Decisions

The project stores transactions in memory using this structure:

```python
transactions = {
    "incomes": [],
    "expenses": []
}
```

This makes the balance calculation easy to understand because incomes and expenses are separated.

Each income or expense is represented by a `Transaction` object instead of a raw list or dictionary. This keeps the transaction data grouped together and makes the code easier to read.

The project uses `tabulate` to make transaction output clearer in the terminal. It also uses `pyfiglet` only for visual presentation of the title.

The CSV export uses write mode so the exported file represents the current program session instead of repeatedly duplicating previous exports.

The program uses Python's built-in `os` module to clear the terminal between actions. This does not require an additional dependency because `os` is part of the Python standard library.

## Limitations

- Transactions are stored only during the current program session unless exported.
- The program does not load previous transactions from CSV when it starts.
- There is no date field yet.
- There is no editing or deleting of existing transactions.
- There is no persistent database.

These limitations are intentional for the first version. The goal of this project is to keep the final CS50P project small, understandable, and complete.

## Future Improvements

Possible future improvements include:

- Load transactions from CSV when the program starts.
- Add dates to transactions.
- Filter transactions by category.
- Show separate income and expense totals.
- Add monthly summaries.
- Add editing and deleting options.
- Replace CSV storage with SQLite.

## What I Learned

This project helped me practice:

- Designing a menu-based CLI program.
- Separating user input from core logic.
- Creating and using a custom class.
- Using object properties.
- Validating numeric input.
- Working with lists and dictionaries together.
- Formatting terminal output with external libraries.
- Improving command-line usability with screen clearing and pauses.
- Exporting data to CSV.
- Writing tests with `pytest` and `monkeypatch`.
