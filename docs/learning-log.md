
# QuantLab Development Log

## Day 1 – Environment Setup and Python Fundamentals

### Completed
- Configured Python development environment.
- Created and activated virtual environment.
- Installed NumPy, Pandas, Matplotlib and Jupyter.
- Created initial Python programs.
- Implemented basic stock return calculations.
- Initialised Git.
- Created GitHub repository and successfully pushed the first commit.
- Installed Codex, Claude Code and Gemini CLI.

### Python Concepts Practised
- Variables and data types.
- Basic arithmetic.
- Financial profit calculations.
- Percentage returns.
- Running Python scripts.

### Financial Exercise

Initial investment: $1,000

Investment return: 20%

Profit: $200

Final investment value: $1,200

### What I've learnt

## Portfolio calculations

- Profit = (Current Price - Purchase Price) * Shares
- Percentage Return = ((Current Price - Purchase Price) / Purchase Price) * 100
- Original Investment = Purchase Price * Shares
- Current Value = Current Price * Shares
- Portfolio Return = ((Total Current Value - Total Investment) / Total Investment) * 100

## Tests

- main(): controls the application workflow
- if __name__ == "__main__": prevents the application from executing automatically when imported by another module.
- unittest: allows us to verify functionality independently.

## Day 2 – Reusable Functions, Validation, Exceptions and Testing

### Completed

- Refactored the portfolio analyser into small, reusable calculation functions.
- Stored the portfolio in a nested dictionary and looped over it to analyse each stock.
- Added a shared `validate_numeric()` helper to check every input.
- Added range checks (no negative prices/shares, no division by zero).
- Raised clear exceptions (`TypeError`, `ValueError`) for invalid input.
- Wrote 32 automated unit tests with `unittest`. All pass.

### 1. Reusable Helper Functions

A function should do **one job**. Instead of one long script, each formula now lives in its own function:

| Function | Returns |
| --- | --- |
| `calculate_profit(purchase_price, current_price, shares)` | Profit or loss in dollars |
| `calculate_percentage_return(purchase_price, current_price)` | Return as a percentage |
| `calculate_investment(purchase_price, shares)` | Original amount invested |
| `calculate_current_value(current_price, shares)` | What the holding is worth now |
| `calculate_portfolio_return(total_investment, total_current_value)` | Whole-portfolio return % |
| `validate_numeric(value, name)` | Nothing. Raises an error if `value` is invalid |

Why this matters:

- **Reuse**: the same function works for any stock, in any script (`from src.portfolio_analyser import calculate_profit`).
- **Testability**: a small function with inputs and a return value is easy to test in isolation.
- **DRY (Don't Repeat Yourself)**: the type checks are written once in `validate_numeric()` and called everywhere, instead of being copied into every function.
- **Return, don't print**: calculation functions `return` values; only `main()` prints. This keeps the maths separate from the display.

### 2. Input Validation

Validation means checking input **before** using it, so bad data fails loudly instead of silently producing a wrong answer.

```python
def validate_numeric(value, name):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be numeric")

    if not math.isfinite(value):
        raise ValueError(f"{name} must be finite.")
```

What I learnt:

- `isinstance(value, (int, float))` checks whether a value is one of several types.
- **Booleans are a trap**: in Python `bool` is a subclass of `int`, so `True == 1` and `isinstance(True, int)` is `True`. Without the explicit `bool` check, `calculate_profit(True, 215, 5)` would quietly calculate a result.
- `math.isfinite()` rejects `float("nan")` and `float("inf")`. `NaN` is especially dangerous because it never raises an error by itself. It just spreads through every calculation.
- The `name` parameter makes error messages specific, e.g. `"Shares must be numeric"`.

Business rules checked inside each function:

| Rule | Reason |
| --- | --- |
| Prices and shares cannot be negative | A negative price or share count isn't meaningful for a simple long position |
| Purchase price must be `> 0` in `calculate_percentage_return` | We divide by it, and dividing by zero is undefined |
| Total investment must be `> 0` in `calculate_portfolio_return` | Same division-by-zero reason |
| Current price **can** be `0` | A company can go bankrupt, which is a valid −100% return |

### 3. Exception Handling

An **exception** is Python's way of saying "something went wrong, and I can't continue normally."

- `raise` creates an exception and stops the function immediately.
- `TypeError`: the value is the **wrong kind** (e.g. the string `"200"`).
- `ValueError`: the value is the right kind but **not allowed** (e.g. `-5` shares, `NaN`).
- Choosing the correct exception type tells the caller *what* went wrong, so they can handle it appropriately.

Raising vs catching:

```python
# Raising: the function refuses bad input
if shares < 0:
    raise ValueError("Shares cannot be negative.")

# Catching: the caller decides what to do about it
try:
    profit = calculate_profit(200, 215, -5)
except ValueError as error:
    print(f"Invalid input: {error}")
```

### 4. Automated Testing

A unit test is code that checks other code automatically. Instead of running the script and eyeballing the output, I can run every check with one command:

```bash
python -m unittest tests.test_portfolio_analyser -v
```

Key `unittest` ideas:

- Tests live in a class that inherits from `unittest.TestCase`, with one class per function being tested.
- Each test method name must start with `test_` so `unittest` can find it.
- `assertEqual(a, b)` checks an exact result.
- `assertAlmostEqual(a, b, places=4)` compares decimals. Floating-point numbers aren't stored exactly, e.g. `0.1 + 0.2 != 0.3`.
- `with self.assertRaises(ValueError):` passes only if the code inside raises that exception. This is how invalid input is tested.

What the tests cover:

- **Normal cases**: profit, loss, positive and negative returns.
- **Edge cases**: break-even, total loss (price = 0), zero shares, zero purchase price.
- **Invalid input**: strings, booleans, `NaN`, infinity, negative values, division by zero.

Result: **32 tests, all passing.**

### Reflections / Next Steps

- `validate_numeric()` could also check ranges (e.g. a `min_value` parameter) to remove the repeated `< 0` checks.
- The `NaN`, infinity and boolean tests currently only cover `calculate_profit()`. The same tests could be added for the other functions.
- Next: load real market data with Pandas instead of a hard-coded portfolio.
