"""Expense model for splitwiser."""

from dataclasses import dataclass
from collections.abc import Iterable

from splitwiser.money import even_split


@dataclass(frozen=True)
class Expense:
    """A shared expense paid by one person for a set of participants."""

    payer: str
    amount_cents: int
    participants: frozenset[str]

    def __init__(self, payer: str, amount_cents: int, participants: Iterable[str]) -> None:
        """Create an expense from a payer, cent amount, and participants."""
        participant_set = frozenset(participants)
        if not payer:
            raise ValueError("payer is required")
        if amount_cents <= 0:
            raise ValueError("amount_cents must be positive")
        if not participant_set:
            raise ValueError("participants cannot be empty")
        if any(not person for person in participant_set):
            raise ValueError("participant names cannot be empty")

        object.__setattr__(self, "payer", payer)
        object.__setattr__(self, "amount_cents", amount_cents)
        object.__setattr__(self, "participants", participant_set)

    def calc_share(self, person: str) -> int:
        """Return how many cents this person owes for the expense."""
        if person not in self.participants:
            return 0

        ordered_people = sorted(self.participants)
        shares = even_split(self.amount_cents, len(ordered_people))
        return shares[ordered_people.index(person)]

    def shares_by_participant(self) -> dict[str, int]:
        """Return each participant's owed share in cents."""
        return {person: self.calc_share(person) for person in sorted(self.participants)}
