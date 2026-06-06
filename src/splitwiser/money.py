"""Money helpers that keep all arithmetic in integer cents."""


def cents_to_dollars(cents: int) -> str:
    """Return a display string such as '$12.34' for an integer cent amount."""
    sign = "-" if cents < 0 else ""
    absolute = abs(cents)
    dollars, pennies = divmod(absolute, 100)
    return f"{sign}${dollars}.{pennies:02d}"


def dollars_to_cents(value: str) -> int:
    """Parse a dollar string into integer cents without using floats."""
    text = value.strip()
    if not text:
        raise ValueError("dollar value cannot be empty")

    sign = -1 if text.startswith("-") else 1
    if text[0] in "+-":
        text = text[1:]
    if text.startswith("$"):
        text = text[1:]

    dollars, dot, cents = text.partition(".")
    if not dollars.isdigit() or (dot and not cents.isdigit()):
        raise ValueError(f"invalid dollar value: {value!r}")
    if len(cents) > 2:
        raise ValueError("dollar value cannot include fractions of a cent")

    cent_text = cents.ljust(2, "0") if dot else "00"
    return sign * (int(dollars) * 100 + int(cent_text))


def even_split(total_cents: int, count: int) -> list[int]:
    """Split cents evenly, distributing remainder cents to early shares."""
    if count <= 0:
        raise ValueError("count must be positive")

    base, remainder = divmod(total_cents, count)
    return [base + (1 if index < remainder else 0) for index in range(count)]
