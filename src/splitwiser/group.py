"""Group model and settlement logic for splitwiser."""

from dataclasses import dataclass

from splitwiser.expense import Expense


@dataclass(frozen=True)
class Transfer:
    """A settle-up payment from one person to another."""

    payer: str
    recipient: str
    amount_cents: int


class Group:
    """A group of people and the expenses they share."""

    def __init__(self, people: list[str] | None = None) -> None:
        """Create a group with optional initial people."""
        self._people: set[str] = set()
        self._expenses: list[Expense] = []
        for person in people or []:
            self.add_person(person)

    @property
    def people(self) -> tuple[str, ...]:
        """Return group members in stable order."""
        return tuple(sorted(self._people))

    @property
    def expenses(self) -> tuple[Expense, ...]:
        """Return recorded expenses in insertion order."""
        return tuple(self._expenses)

    def add_person(self, person: str) -> None:
        """Add a person to the group."""
        if not person:
            raise ValueError("person is required")
        self._people.add(person)

    def add_expense(self, expense: Expense) -> None:
        """Record an expense and add any referenced people to the group."""
        self.add_person(expense.payer)
        for person in expense.participants:
            self.add_person(person)
        self._expenses.append(expense)

    # TODO(issue): expose group total spend
    def balances(self) -> dict[str, int]:
        """Return each person's net balance in cents."""
        balances = {person: 0 for person in self._people}
        for expense in self._expenses:
            balances[expense.payer] += expense.amount_cents
            for person in expense.participants:
                balances[person] -= expense.calc_share(person)
        return dict(sorted(balances.items()))

    def settle_up(self) -> list[Transfer]:
        """Return a minimal set of transfers that settles all balances."""
        balances = self.balances()
        debtors = sorted(
            [(person, -amount) for person, amount in balances.items() if amount < 0],
            key=lambda item: item[0],
        )
        creditors = sorted(
            [(person, amount) for person, amount in balances.items() if amount > 0],
            key=lambda item: item[0],
        )

        transfers: list[Transfer] = []
        debtor_index = 0
        creditor_index = 0
        while debtor_index < len(debtors) and creditor_index < len(creditors):
            debtor, debt = debtors[debtor_index]
            creditor, credit = creditors[creditor_index]
            amount = min(debt, credit)
            transfers.append(Transfer(debtor, creditor, amount))

            debt -= amount
            credit -= amount
            debtors[debtor_index] = (debtor, debt)
            creditors[creditor_index] = (creditor, credit)
            if debt == 0:
                debtor_index += 1
            if credit == 0:
                creditor_index += 1

        return transfers
