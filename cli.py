import argparse
import csv
import json
from pathlib import Path
from typing import List

from ledger import SplitLedger

DEFAULT_STATE = Path("ledger_state.json")


def load_ledger(state_path: Path, default_members: List[str]) -> SplitLedger:
    if not state_path.exists():
        return SplitLedger(members=default_members)
    data = json.loads(state_path.read_text(encoding="utf-8"))
    ledger = SplitLedger(members=data["members"])
    for item in data.get("expenses", []):
        ledger.add_expense(
            description=item["description"],
            amount=item["amount"],
            paid_by=item["paid_by"],
            participants=item.get("participants"),
        )
    return ledger


def save_ledger(state_path: Path, ledger: SplitLedger) -> None:
    payload = {
        "members": ledger.members,
        "expenses": [
            {
                "description": exp.description,
                "amount": exp.amount,
                "paid_by": exp.paid_by,
                "participants": exp.participants,
            }
            for exp in ledger.expenses
        ],
    }
    state_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="UPI Split Ledger CLI")
    parser.add_argument("--state", type=Path, default=DEFAULT_STATE)
    subparsers = parser.add_subparsers(dest="command", required=True)

    init_cmd = subparsers.add_parser("init", help="Initialize household members")
    init_cmd.add_argument("members", nargs="+")

    add_cmd = subparsers.add_parser("add", help="Record a shared expense")
    add_cmd.add_argument("--desc", required=True)
    add_cmd.add_argument("--amount", type=float, required=True)
    add_cmd.add_argument("--paid-by", required=True)
    add_cmd.add_argument("--participants", nargs="*")

    subparsers.add_parser("balances", help="Show net balances")

    csv_cmd = subparsers.add_parser("import-csv", help="Import rows from a CSV")
    csv_cmd.add_argument("csv_path", type=Path)

    args = parser.parse_args()

    if args.command == "init":
        ledger = SplitLedger(members=args.members)
        save_ledger(args.state, ledger)
        print(f"Initialized ledger for: {', '.join(args.members)}")
        return

    ledger = load_ledger(args.state, default_members=[])

    if args.command == "add":
        ledger.add_expense(args.desc, args.amount, args.paid_by, args.participants or None)
        save_ledger(args.state, ledger)
        print("Expense recorded.")
    elif args.command == "balances":
        for person, bal in ledger.net_balances().items():
            status = "gets back" if bal > 0 else ("owes" if bal < 0 else "settled")
            print(f"{person}: {bal:+.2f} ({status})")
    elif args.command == "import-csv":
        with args.csv_path.open(newline="", encoding="utf-8") as handle:
            reader = csv.DictReader(handle)
            count = 0
            for row in reader:
                participants = [p.strip() for p in row["participants"].split("|") if p.strip()]
                ledger.add_expense(
                    description=row["description"],
                    amount=float(row["amount"]),
                    paid_by=row["paid_by"].strip(),
                    participants=participants or None,
                )
                count += 1
        save_ledger(args.state, ledger)
        print(f"Imported {count} expense(s).")


if __name__ == "__main__":
    main()
