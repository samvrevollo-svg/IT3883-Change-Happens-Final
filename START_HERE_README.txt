# CHANGE HAPPENS.
### A Pocket Change Translator

**IT 3883 – Advanced Application Development | Final Exam**

**Student:** Samantha Varela

---

## About the Project

What if you could describe a handful of coins in a regular sentence and have a program figure out exactly how much they're worth?

That's the idea behind **Change Happens**, a Python application that takes simple English-style descriptions of U.S. coins and converts them into a total dollar amount.

For example:

**Input:**
```text
1 penny and 2 nickels
```

**Output:**
```text
$0.11
```

The goal was to build a program that is simple to use, accurate with money calculations, and able to handle common input mistakes.

## Supported Coins

| Coin | Value |
|---|---:|
| Penny | $0.01 |
| Nickel | $0.05 |
| Dime | $0.10 |
| Quarter | $0.25 |

Both singular and plural coin names are supported.

## Project Development

This project follows an abbreviated Software Development Life Cycle (SDLC), organized into two development sprints.

### Sprint 1 – Initial Development

The first version focused on the core functionality:
- Defining the program requirements.
- Designing the algorithm using pseudocode.
- Developing the initial Python implementation.
- Testing the program using the examples provided in the exam.

Testing helped identify limitations involving capitalization, spacing, invalid denominations, and incorrectly formatted input.

### Sprint 2 – Improvements and Corrections

The second version builds on those findings:
- Improved input handling and validation.
- Case-insensitive coin recognition.
- More flexible spacing and input parsing.
- Integer-cent calculations for more reliable money handling.
- Clearer error messages and retry functionality.
- Additional automated tests using Python's `unittest` framework.

## Technologies Used

- **Python 3** – Main programming language.
- **Dictionaries** – Store coin denominations and their values.
- **Regular Expressions** – Help interpret and separate input groups.
- **unittest** – Automated testing framework.

## Running the Program

Make sure Python 3 is installed.

Navigate to the `Sprint_2` folder and run:

```bash
python Sprint_2_Change_Happens.py
```

Example input:

```text
4 dimes and 7 quarters
```

Expected output:

```text
$2.15
```

## Running the Automated Tests

From inside the `Sprint_2` folder, run:

```bash
python -m unittest Sprint_2_Unit_Tests.py -v
```

The automated test suite includes the eight required exam examples and additional validation and edge-case tests.

## Repository Structure

```text
IT3883-Change-Happens-Final/
│
├── Sprint_1/
│   ├── Sprint_1_Change_Happens.py
│   ├── Sprint_1_Design.docx
│   ├── Sprint_1_Requirements.docx
│   └── Sprint_1_Testing.docx
│
├── Sprint_2/
│   ├── Sprint_2_Change_Happens.py
│   ├── Sprint_2_Corrected_Design.docx
│   ├── Sprint_2_Corrected_Requirements.docx
│   ├── Sprint_2_Testing.docx
│   ├── Sprint_2_Unit_Tests.py
│   └── Sprint_2_Test_Run.txt
│
└── README.md
```

## Final Thoughts

This project was an opportunity to work through the software development process instead of jumping straight to the final solution. Building an initial version, testing it, identifying weaknesses, and improving the implementation helped demonstrate why each stage of development matters.

**Thanks for checking out Change Happens!**
