\# UPI Split Ledger



A lightweight, modular Python CLI tool for tracking shared household expenses paid via UPI and calculating net balances (who owes whom).



\## Why Manual \& CSV-Only?

Consumer UPI apps do not offer open real-time webhooks for personal accounts. This tool intentionally uses manual CLI entry and local CSV imports—keeping the project self-contained, testable, and free of sensitive banking credentials.



\## Project Structure

\- `ledger.py` — Core `Expense` and `SplitLedger` dataclasses, input validation, and balance calculation.

\- `cli.py` — `argparse` command-line interface (`init`, `add`, `balances`, `import-csv`) with local JSON state (`ledger\_state.json`).

\- `test\_ledger.py` — Automated `unittest` suite covering equal splits, partial participants, and validation errors.



\## Quick Start

```bash

\# Run unit tests

python -m unittest discover -v



\# Initialize household members

python cli.py init Asha Ravi



\# Record a shared expense

python cli.py add --desc "Electricity Bill" --amount 1500 --paid-by Asha



\# View net balances

python cli.py balances



