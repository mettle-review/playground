# METTLE.md — context for code review
## Product
Ledger: a small library that moves money between customer accounts for a payments company.
## Users & business
Finance teams. A wrong balance is a support ticket and a regulatory problem.
## Priorities
1. Correct balances: money is never created, lost or double-spent.
2. Simplicity over speed.
## Invariants
1. No account balance is ever negative.
2. Money is whole cents (int). Floats never touch an amount.
3. A transfer never changes the total money in the ledger, fees included: a fee moves to the `fees` account.
4. Replaying a transfer with the same idempotency key changes nothing.
## Architecture
`ledger/ledger.py` holds accounts in memory behind one lock. `ledger/api.py` is the only entry point callers use.
## Load
Many threads call `api.transfer` at once.
## Patterns
Errors are `LedgerError` subclasses. Tests are stdlib unittest.
## Run & test
`python -m unittest discover -s tests -v`. No services.
## Evidence
Any change to balances needs a test that fails without it.
