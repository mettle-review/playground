import threading


class LedgerError(Exception):
    pass


class InsufficientFunds(LedgerError):
    pass


class UnknownAccount(LedgerError):
    pass


class Ledger:
    """Accounts in memory. Amounts are whole cents."""

    def __init__(self):
        self._balances = {}
        self._lock = threading.Lock()

    def open(self, account, cents=0):
        if not isinstance(cents, int) or cents < 0:
            raise LedgerError("opening balance must be whole cents, not negative")
        with self._lock:
            self._balances[account] = cents

    def balance(self, account):
        with self._lock:
            if account not in self._balances:
                raise UnknownAccount(account)
            return self._balances[account]

    def total(self):
        with self._lock:
            return sum(self._balances.values())

    def transfer(self, source, target, cents):
        if not isinstance(cents, int) or cents <= 0:
            raise LedgerError("amount must be whole cents, above zero")
        with self._lock:
            for account in (source, target):
                if account not in self._balances:
                    raise UnknownAccount(account)
            if self._balances[source] < cents:
                raise InsufficientFunds(source)
            self._balances[source] -= cents
            self._balances[target] += cents
