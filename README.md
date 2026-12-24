
# QuantLab – Quantitative Financial Analysis Platform

## Overview

QuantLab is a Python-based quantitative financial research project focused on financial data processing, statistical analysis, quantitative modelling and machine learning.

The long-term goal is a platform that retrieves and analyses historical stock market data, calculates financial indicators, explores market behaviour and applies machine learning techniques to financial prediction.

## What QuantLab Does Today

QuantLab is in its early stages. It currently provides a **portfolio analyser** that takes a small portfolio of stocks and reports how each holding, and the portfolio as a whole, has performed.

For each stock it calculates:

- Profit or loss
- Percentage return
- Original investment
- Current value
- Status: `PROFITABLE`, `LOSS` or `BREAK-EVEN`

For the whole portfolio it calculates:

- Total profit or loss
- Total investment
- Total current value
- Overall portfolio return

The portfolio is currently hard-coded in `main()` inside `src/portfolio_analyser.py`. Live market data is planned (see the roadmap below).

## Features

- **Reusable calculation functions**: each financial formula is a small, independent function that can be imported and reused.
- **Input validation**: every function rejects invalid input before calculating:
  - non-numeric values such as `"200"` or `None` → `TypeError`
  - booleans (`True`/`False`), which Python would otherwise treat as `1`/`0` → `TypeError`
  - `NaN` and infinity → `ValueError`
  - negative prices or share counts → `ValueError`
  - zero purchase price or zero total investment, which would cause division by zero → `ValueError`
- **Automated tests**: 32 unit tests cover normal results, edge cases (break-even, total loss, zero values) and invalid input.

### Financial Formulas

| Metric | Formula |
| --- | --- |
| Profit | `(current_price - purchase_price) × shares` |
| Percentage return | `(current_price - purchase_price) / purchase_price × 100` |
| Original investment | `purchase_price × shares` |
| Current value | `current_price × shares` |
| Portfolio return | `(total_current_value - total_investment) / total_investment × 100` |

**Assumptions:** these are simple (non-annualised) returns. They ignore dividends, transaction fees, taxes and currency effects, and each holding is assumed to be bought at a single price.

## Project Structure

```text
QuantLab/
├── src/
│   ├── portfolio_analyser.py   # Portfolio calculations, validation and report
│   ├── financial_basics.py     # Early single-stock return example
│   └── main.py                 # Environment check / welcome script
├── tests/
│   └── test_portfolio_analyser.py   # Unit tests (unittest)
├── docs/
│   └── learning-log.md         # Development and learning journal
├── AGENTS.md                   # Instructions for AI coding assistants
└── README.md
```

## Technologies

### Currently used

- Python 3 (developed on Python 3.14)
- `unittest`, Python's built-in testing framework
- `math`, used for `math.isfinite` in input validation
- Git and GitHub

### Installed for upcoming work

- NumPy
- Pandas
- Matplotlib
- Jupyter Notebook

### Planned

- Scikit-learn (machine learning)
- Streamlit (interactive dashboard)

## How to Run

### 1. Clone the repository

```bash
git clone <repository-url>
cd QuantLab
```

### 2. Create and activate a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate        # macOS / Linux
# .venv\Scripts\activate         # Windows
```

### 3. Install dependencies

The portfolio analyser uses only the Python standard library, so nothing needs to be installed to run it or its tests. To set up the libraries for upcoming work:

```bash
pip install numpy pandas matplotlib jupyter
```

### 4. Run the portfolio analyser

Run these commands from the project root folder:

```bash
python -m src.portfolio_analyser
```

Example output (last lines):

```text
Total Portfolio Profit/Loss: $5
Total Investment: $3300
Total Current Value: $3305
Overall Portfolio Return: 0.15%
```

### 5. Run the tests

```bash
python -m unittest tests.test_portfolio_analyser -v
```

`-v` (verbose) prints each test name and its result. A successful run ends with:

```text
Ran 32 tests in 0.001s

OK
```

### Using the functions in your own code

```python
from src.portfolio_analyser import calculate_profit, calculate_percentage_return

calculate_profit(200, 215, 5)             # 75
calculate_percentage_return(200, 215)     # 7.5
calculate_profit("200", 215, 5)           # raises TypeError
```

## Development Progress

- [x] Python environment setup.
- [x] Initial Python programs.
- [x] Basic financial return calculations.
- [x] Git and GitHub integration.
- [x] Python data structures and control flow (portfolio dictionary, loops, conditionals).
- [x] Reusable portfolio analysis functions.
- [x] Input validation and exception handling.
- [x] Automated unit testing.
- [ ] Financial data collection.
- [ ] Quantitative financial analysis (risk metrics, indicators).
- [ ] Machine learning models.
- [ ] Interactive dashboard.

## Project Status

Under active development.
