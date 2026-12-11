# CHANGE HAPPENS. | IT 3883 | Sprint 2
# Improved version: flexible spacing, case-insensitive parsing, validation,
# integer-cent calculations, and friendly recovery from invalid input.

import re

# Values are stored as cents (integers), not decimals.
COIN_VALUES = {
    "penny": 1, "pennies": 1,
    "nickel": 5, "nickels": 5,
    "dime": 10, "dimes": 10,
    "quarter": 25, "quarters": 25
}


def convert_coins(description):
    """Return the total value in cents, or raise ValueError for invalid input."""
    if not isinstance(description, str):
        raise ValueError("Please enter your coin description as text.")

    cleaned = description.strip().lower()
    if not cleaned:
        raise ValueError("Nothing was entered. Add a quantity and coin name.")

    # 'and' must be a separate word; flexible whitespace is allowed around it.
    groups = re.split(r"\s+and\s+", cleaned)

    total_cents = 0

    for group in groups:
        words = group.split()

        if len(words) != 2:
            raise ValueError(
                f"I couldn't read '{group}'. Each part should look like '3 dimes'."
            )

        quantity_text, denomination = words

        if not quantity_text.isdigit():
            raise ValueError(f"'{quantity_text}' isn't a whole-number quantity.")

        quantity = int(quantity_text)
        if quantity <= 0:
            raise ValueError("Coin quantities must be greater than zero.")

        if denomination not in COIN_VALUES:
            supported = "pennies, nickels, dimes, and quarters"
            raise ValueError(
                f"'{denomination}' isn't supported. Try {supported}."
            )

        total_cents += quantity * COIN_VALUES[denomination]

    return total_cents


def format_dollars(total_cents):
    """Format an integer number of cents as dollars with exactly two decimals."""
    dollars, cents = divmod(total_cents, 100)
    return f"${dollars}.{cents:02d}"


def main():
    print("=" * 48)
    print("CHANGE HAPPENS.")
    print("Your pocket change, translated.")
    print("Coins accepted: pennies | nickels | dimes | quarters")
    print("Example: 1 penny and 2 nickels")
    print("=" * 48)

    while True:
        description = input("\\nWhat coins are we counting? (or type 'quit'): ")

        if description.strip().lower() in {"quit", "exit"}:
            print("Thanks for counting with Change Happens. See you next time!")
            break

        try:
            total_cents = convert_coins(description)
            print(f"Your change adds up to {format_dollars(total_cents)}.")
            break
        except ValueError as error:
            print(f"Quick fix: {error}")
            print("Give it another try. You’ve got this!")


if __name__ == "__main__":
    main()
