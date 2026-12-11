# CHANGE HAPPENS. | IT 3883 | Sprint 1
# First pass: a straightforward converter for correctly formatted input.

COIN_VALUES = {
    "penny": 0.01, "pennies": 0.01,
    "nickel": 0.05, "nickels": 0.05,
    "dime": 0.10, "dimes": 0.10,
    "quarter": 0.25, "quarters": 0.25
}


def convert_coins(description):
    """Convert a valid, lowercase coin description into dollars."""
    total = 0.0

    # Sprint 1 assumes each group looks like: number + coin name.
    groups = description.split(" and ")

    for group in groups:
        words = group.split()
        quantity = int(words[0])
        denomination = words[1]
        total += quantity * COIN_VALUES[denomination]

    return total


def main():
    print("CHANGE HAPPENS. | Pocket Change Translator")
    description = input("Describe your coins (example: 1 penny and 2 nickels): ")
    print(f"Your change adds up to ${convert_coins(description):.2f}")


if __name__ == "__main__":
    main()
