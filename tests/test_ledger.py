import unittest

from ledger.ledger import InsufficientFunds, Ledger, LedgerError, UnknownAccount


class TransferTest(unittest.TestCase):
    def setUp(self):
        self.ledger = Ledger()
        self.ledger.open("alice", 1000)
        self.ledger.open("bob", 0)

    def test_moves_money(self):
        self.ledger.transfer("alice", "bob", 400)
        self.assertEqual(self.ledger.balance("alice"), 600)
        self.assertEqual(self.ledger.balance("bob"), 400)

    def test_total_is_unchanged(self):
        self.ledger.transfer("alice", "bob", 400)
        self.assertEqual(self.ledger.total(), 1000)

    def test_refuses_overdraft(self):
        with self.assertRaises(InsufficientFunds):
            self.ledger.transfer("alice", "bob", 1001)
        self.assertEqual(self.ledger.balance("alice"), 1000)

    def test_refuses_float_amount(self):
        with self.assertRaises(LedgerError):
            self.ledger.transfer("alice", "bob", 1.5)

    def test_fee_goes_to_fees_account(self):
        self.ledger.transfer("alice", "bob", 400, fee_percent=1)
        self.assertEqual(self.ledger.balance("alice"), 596)
        self.assertEqual(self.ledger.balance("bob"), 400)
        self.assertEqual(self.ledger.balance("fees"), 4)

    def test_same_key_runs_once(self):
        self.ledger.transfer("alice", "bob", 100, key="k1")
        self.ledger.transfer("alice", "bob", 100, key="k1")
        self.assertEqual(self.ledger.balance("bob"), 100)

    def test_unknown_account(self):
        with self.assertRaises(UnknownAccount):
            self.ledger.transfer("alice", "carol", 1)


if __name__ == "__main__":
    unittest.main()
