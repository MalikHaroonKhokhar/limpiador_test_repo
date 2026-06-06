from splitwiser import Expense, Group, Transfer


def test_group_adds_people_from_expenses() -> None:
    group = Group()

    group.add_expense(Expense("Ava", 300, {"Ava", "Ben", "Cam"}))

    assert group.people == ("Ava", "Ben", "Cam")


def test_group_balances_single_expense() -> None:
    group = Group(["Ava", "Ben", "Cam"])

    group.add_expense(Expense("Ava", 300, {"Ava", "Ben", "Cam"}))

    assert group.balances() == {"Ava": 200, "Ben": -100, "Cam": -100}


def test_group_balances_multiple_expenses() -> None:
    group = Group(["Ava", "Ben", "Cam"])

    group.add_expense(Expense("Ava", 99, {"Ava", "Ben", "Cam"}))
    group.add_expense(Expense("Ben", 60, {"Ben", "Cam"}))

    assert group.balances() == {"Ava": 66, "Ben": -3, "Cam": -63}


def test_group_settle_up_minimal_transfers() -> None:
    group = Group(["Ava", "Ben", "Cam"])

    group.add_expense(Expense("Ava", 300, {"Ava", "Ben", "Cam"}))
    group.add_expense(Expense("Ben", 150, {"Ben", "Cam"}))

    assert group.settle_up() == [
        Transfer("Ben", "Ava", 25),
        Transfer("Cam", "Ava", 175),
    ]


def test_group_has_no_transfers_when_balanced() -> None:
    group = Group(["Ava", "Ben"])

    group.add_expense(Expense("Ava", 100, {"Ava", "Ben"}))
    group.add_expense(Expense("Ben", 100, {"Ava", "Ben"}))

    assert group.settle_up() == []
