from .ledger import Ledger

_ledger = Ledger()


def ledger():
    return _ledger


def transfer(source, target, cents):
    """The entry point callers use."""
    _ledger.transfer(source, target, cents)
    return {"source": _ledger.balance(source), "target": _ledger.balance(target)}
