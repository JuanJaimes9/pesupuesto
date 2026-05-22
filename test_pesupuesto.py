from pesupuesto import create_transaction, get_amount, show_balance
from classes import Transaction
import pytest


def test_show_balance():
    transactions = {
        "incomes":
            [Transaction("income", 1000, "Salary", "")],
        "expenses":
            [Transaction("expense", 500, "Rent", "")]
        }
    assert show_balance(transactions) == 500


def test_transaction_str():
    transaction = Transaction("income", 1000, "Salary", "monthly")
    assert str(transaction) == "Income | $1000.00 | Salary | monthly"


def test_create_transaction(monkeypatch):
    inputs = iter([100, "salary", "monthly pay"])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    transaction = create_transaction("income")

    assert transaction.kind == "income"
    assert transaction.amount == 100
    assert transaction.category == "salary"
    assert transaction.note == "monthly pay"


def test_get_amount(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "100.50")

    assert get_amount() == 100.50