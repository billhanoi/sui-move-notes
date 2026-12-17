"""Read-only Sui GraphQL helper (stdlib only). Never signs or sends transactions."""
import json
import sys
import urllib.request

RPC = "https://graphql.testnet.sui.io/graphql"


def call(query, variables=None, url=RPC):
    body = json.dumps({"query": query, "variables": variables or {}}).encode()
    req = urllib.request.Request(url, body, {"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=20) as r:
        data = json.load(r)
    if data.get("errors"):
        raise RuntimeError(data["errors"])
    return data["data"]


def mist_to_sui(mist):
    return int(mist) / 1_000_000_000


def main(argv):
    if len(argv) >= 2 and argv[1] == "checkpoint":
        print(call("{ checkpoint { sequenceNumber } }")["checkpoint"]["sequenceNumber"])
    elif len(argv) >= 3 and argv[1] == "balance":
        total = call("query($a: SuiAddress!){ address(address: $a){ balance(coinType: \"0x2::sui::SUI\") { totalBalance } } }", {"a": argv[2]})["address"]["balance"]["totalBalance"]
        print(f"{mist_to_sui(total)} SUI")
    else:
        print("usage: sui_rpc.py checkpoint | balance <address>")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
