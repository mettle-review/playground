from .ledger import Ledger

_ledger = Ledger()


def ledger():
    return _ledger


def transfer(source, target, cents, fee_percent=0, key=None):
    """The entry point callers use."""
    _ledger.transfer(source, target, cents, fee_percent, key)
    return {"source": _ledger.balance(source), "target": _ledger.balance(target)}
