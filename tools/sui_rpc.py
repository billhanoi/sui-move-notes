"""Read-only Sui JSON-RPC helper (stdlib only). Never signs or sends transactions."""
import json
import sys
import urllib.request

RPC = "https://fullnode.testnet.sui.io:443"


def call(method, params=None, url=RPC):
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": method, "params": params or []}).encode()
    req = urllib.request.Request(url, body, {"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=20) as r:
        data = json.load(r)
    if "error" in data:
        raise RuntimeError(data["error"])
    return data["result"]


def mist_to_sui(mist):
    return int(mist) / 1_000_000_000


def main(argv):
    if len(argv) >= 2 and argv[1] == "checkpoint":
        print(call("sui_getLatestCheckpointSequenceNumber"))
    elif len(argv) >= 3 and argv[1] == "balance":
        total = call("suix_getBalance", [argv[2]])["totalBalance"]
        print(f"{mist_to_sui(total)} SUI")
    else:
        print("usage: sui_rpc.py checkpoint | balance <address>")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
