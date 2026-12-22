from dataclasses import dataclass, field
from typing import Dict, List


@dataclass
class Expense:
    description: str
    amount: float
    paid_by: str
    participants: List[str]


@dataclass
class SplitLedger:
    members: List[str]
    expenses: List[Expense] = field(default_factory=list)

    def add_expense(
        self, description: str, amount: float, paid_by: str, participants: List[str] | None = None
    ) -> None:
        if amount <= 0:
            raise ValueError("Amount must be greater than zero.")
        if paid_by not in self.members:
            raise ValueError(f"{paid_by} is not a registered household member.")

        active_participants = participants if participants else self.members
        if not active_participants:
            raise ValueError("At least one participant is required.")
        for person in active_participants:
            if person not in self.members:
                raise ValueError(f"{person} is not a registered household member.")

        self.expenses.append(
            Expense(
                description=description.strip(),
                amount=round(float(amount), 2),
                paid_by=paid_by,
                participants=list(active_participants),
            )
        )

    def net_balances(self) -> Dict[str, float]:
        balances = {member: 0.0 for member in self.members}
        for exp in self.expenses:
            balances[exp.paid_by] += exp.amount
            share = exp.amount / len(exp.participants)
            for person in exp.participants:
                balances[person] -= share
        return {member: round(bal, 2) for member, bal in balances.items()}
