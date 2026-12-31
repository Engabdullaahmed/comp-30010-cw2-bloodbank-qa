COMPATIBLE = {
    "O-": ["O-"],
    "O+": ["O-", "O+"],
    "A-": ["O-", "A-"],
    "A+": ["O-", "O+", "A-", "A+"],
    "B-": ["O-", "B-"],
    "B+": ["O-", "O+", "B-", "B+"],
    "AB-": ["O-", "A-", "B-", "AB-"],
    "AB+": ["O-", "O+", "A-", "A+", "B-", "B+", "AB-", "AB+"],
}

def select_units(stock, group, qty, today):
    if group not in COMPATIBLE or qty < 1:
        raise ValueError("invalid blood group or quantity")
    chosen = []
    for unit in sorted(stock, key=lambda u: u["expiry"]):
        if len(chosen) == qty:
            break
        if unit["expiry"] < today:
            continue
        if not unit.get("screened", False):
            continue
        if unit["group"] in COMPATIBLE[group]:
            chosen.append(unit["id"])
    return chosen
