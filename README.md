# Splitwiser

Splitwiser is a minimalist Python library for tracking and settling shared group expenses accurately using integer cents.

## Features

- Tracks expenses shared among participants.
- Computes settlements to determine dues after expenses.
- Works with integer cents to prevent floating-point errors.

## Installation

To install Splitwiser, ensure you have Python 3.10 or higher, then run:

```bash
pip install .
```

For development and testing purposes, consider installing it in editable mode:

```bash
pip install -e .
```

## Usage

After installation, you can run the test suite to verify everything is working correctly:

```bash
python -m pytest
```

## Project Layout

- `src/splitwiser/expense.py`: Defines the `Expense` model for shared expenses.
- `src/splitwiser/group.py`: Contains the `Group` model and settlement computations.
- `src/splitwiser/money.py`: Includes utility functions for handling money as integer cents.
- `tests/`: Directory containing unit tests for library functions.

## License

This project is licensed under the terms of the MIT license.
