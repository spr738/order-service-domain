"""Order lifecycle and invoice domain service."""
def solve(data):
    catalog, actions = data
    orders = {}
    for action in actions:
        op, oid = action
        if op == "create":
            if oid in orders:
                raise ValueError("Duplicate order")
            orders[oid] = {"status":"created","total":sum(p*q for p,q in catalog[oid])}
        elif op == "ship":
            if oid not in orders or orders[oid]["status"] != "created":
                raise ValueError("Invalid transition")
            orders[oid]["status"] = "shipped"
        else:
            raise ValueError("Unknown action")
    return orders

if __name__ == "__main__":
    import json, sys
    from pathlib import Path
    path = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name("demo.json")
    print(json.dumps(solve(json.loads(path.read_text(encoding="utf-8"))), indent=2))
