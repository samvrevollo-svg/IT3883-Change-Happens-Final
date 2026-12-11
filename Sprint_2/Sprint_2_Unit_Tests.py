# CHANGE HAPPENS. | Sprint 2 verification tests
# Run with: python -m unittest Sprint_2_Unit_Tests.py

import unittest
from Sprint_2_Change_Happens import convert_coins, format_dollars


class CoinConverterTests(unittest.TestCase):
    def test_professor_examples(self):
        examples = [
            ("1 penny and 2 nickels", 11),
            ("4 dimes and 7 quarters", 215),
            ("1 quarter and 3 pennies", 28),
            ("21 pennies and 17 dimes and 52 quarters", 1491),
            ("95 dimes and 73 quarters and 22 nickels and 36 pennies", 2921),
            ("1 nickel and 17 quarters", 430),
            ("21 nickels and 15 pennies", 120),
            ("1 dime and 1 nickel and 1 penny and 1 quarter", 41),
        ]
        for description, expected_cents in examples:
            with self.subTest(description=description):
                self.assertEqual(convert_coins(description), expected_cents)

    def test_capitalization_and_extra_spaces(self):
        self.assertEqual(convert_coins("  1 PENNY   AND   2 Nickels  "), 11)

    def test_single_coin_group(self):
        self.assertEqual(convert_coins("3 quarters"), 75)

    def test_empty_input(self):
        with self.assertRaises(ValueError):
            convert_coins("   ")

    def test_zero_quantity(self):
        with self.assertRaises(ValueError):
            convert_coins("0 dimes")

    def test_negative_quantity(self):
        with self.assertRaises(ValueError):
            convert_coins("-2 pennies")

    def test_non_numeric_quantity(self):
        with self.assertRaises(ValueError):
            convert_coins("two pennies")

    def test_unsupported_coin(self):
        with self.assertRaises(ValueError):
            convert_coins("1 dollar")

    def test_missing_denomination(self):
        with self.assertRaises(ValueError):
            convert_coins("3")

    def test_incomplete_group(self):
        with self.assertRaises(ValueError):
            convert_coins("1 penny and")

    def test_currency_formatting(self):
        self.assertEqual(format_dollars(11), "$0.11")
        self.assertEqual(format_dollars(430), "$4.30")
        self.assertEqual(format_dollars(1400), "$14.00")


if __name__ == "__main__":
    unittest.main(verbosity=2)
