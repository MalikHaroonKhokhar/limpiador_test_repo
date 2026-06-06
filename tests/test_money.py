import pytest

from splitwiser.money import cents_to_dollars, dollars_to_cents, even_split


def test_formats_cents_as_dollars() -> None:
    assert cents_to_dollars(1234) == "$12.34"
    assert cents_to_dollars(-5) == "-$0.05"


def test_parses_dollars_to_cents_without_floats() -> None:
    assert dollars_to_cents("$12.34") == 1234
    assert dollars_to_cents("-0.05") == -5
    assert dollars_to_cents("7") == 700


def test_rejects_fractional_cents() -> None:
    with pytest.raises(ValueError):
        dollars_to_cents("$1.234")


def test_even_split_distributes_remainder_cents() -> None:
    shares = even_split(100, 3)

    assert shares == [34, 33, 33]
    assert sum(shares) == 100


def test_even_split_requires_positive_count() -> None:
    with pytest.raises(ValueError):
        even_split(100, 0)
