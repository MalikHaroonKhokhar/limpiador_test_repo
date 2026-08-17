# Splitwiser

Splitwiser is a compact Python library designed to simplify the management of shared expenses within groups, ensuring everyone knows who owes whom, once all shared costs are recorded.

## Features

- Easy tracking of group expenses in integer cents to maintain accuracy.
- Automated calculation of who owes whom, ensuring fair money settlement among group members.

## Setup

To set up Splitwiser, proceed with the following steps:

1. **Clone the repository:**

   ```bash
   git clone <repository-url>
   cd splitwiser
   ```

2. **Install dependencies:**

   It is advisable to install the package in editable mode if you are planning to contribute:

   ```bash
   pip install -e .
   ```

## Usage

Here is a simple example demonstrating how to use Splitwiser:

```python
from splitwiser.expense import Expense
from splitwiser.group import Group

# Example usage
expense = Expense("Ava", 300, {"Ava", "Ben", "Cam"})
group = Group()
group.add_expense(expense)

# Calculate settlements
# ...
```

## Testing

Ensure everything is running smoothly by executing the test cases using:

```bash
python -m pytest
```

## Project Structure

- **src/splitwiser/**: Contains the main library files including:
  - `expense.py`: Manages individual expenses.
  - `group.py`: Manages the group of people and their shared expenses.
  - `money.py`: Contains utilities for handling monetary values.

- **tests/**: Holds the unit test files for validating functionality, such as:
  - `test_expense.py`
  - `test_group.py`
  - `test_money.py`
