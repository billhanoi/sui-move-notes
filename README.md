# sui-move-notes

Notes and a tiny read-only tool from my first weeks learning Sui and Move.

## Contents
- `notes/objects-and-ownership.md` – how Sui's object model differs from account-based chains
- `notes/move-basics.md` – abilities, `key`/`store`, `entry` functions
- `tools/sui_rpc.py` – read-only JSON-RPC helper (testnet by default, stdlib only)
- `move/counter/` – a minimal shared-counter package (not yet published; build with `sui move build`)

## Run the tool
```
python tools/sui_rpc.py checkpoint
python tools/sui_rpc.py balance <address>
python -m unittest tools/test_sui_rpc.py
```
It never signs or sends transactions.
