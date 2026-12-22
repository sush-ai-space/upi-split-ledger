import unittest

from ledger import SplitLedger


class TestSplitLedger(unittest.TestCase):
    def test_equal_split_balances(self) -> None:
        ledger = SplitLedger(["Asha", "Ravi"])
        ledger.add_expense("Groceries", 1200.0, "Asha")
        balances = ledger.net_balances()
        self.assertEqual(balances["Asha"], 600.0)
        self.assertEqual(balances["Ravi"], -600.0)

    def test_partial_participants(self) -> None:
        ledger = SplitLedger(["Asha", "Ravi", "Meera"])
        ledger.add_expense("Internet", 900.0, "Meera", participants=["Asha", "Meera"])
        balances = ledger.net_balances()
        self.assertEqual(balances["Meera"], 450.0)
        self.assertEqual(balances["Asha"], -450.0)
        self.assertEqual(balances["Ravi"], 0.0)

    def test_invalid_amount_raises(self) -> None:
        ledger = SplitLedger(["Asha", "Ravi"])
        with self.assertRaises(ValueError):
            ledger.add_expense("Invalid", 0, "Asha")

    def test_unknown_member_raises(self) -> None:
        ledger = SplitLedger(["Asha", "Ravi"])
        with self.assertRaises(ValueError):
            ledger.add_expense("Cab", 300, "Kiran")


if __name__ == "__main__":
    unittest.main()
