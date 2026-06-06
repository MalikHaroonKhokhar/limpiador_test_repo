import pytest

from splitwiser import Expense


def test_expense_calculates_participant_shares() -> None:
    expense = Expense("Ava", 99, {"Ava", "Ben", "Cam"})

    assert expense.calc_share("Ava") == 33
    assert expense.calc_share("Ben") == 33
    assert expense.calc_share("Dana") == 0


def test_expense_returns_all_shares() -> None:
    expense = Expense("Ava", 102, {"Ava", "Ben", "Cam"})

    assert expense.shares_by_participant() == {"Ava": 34, "Ben": 34, "Cam": 34}


def test_expense_requires_valid_amount_and_participants() -> None:
    with pytest.raises(ValueError):
        Expense("Ava", 0, {"Ava"})

    with pytest.raises(ValueError):
        Expense("Ava", 100, set())
