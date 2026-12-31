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
    chosen = []
    for unit in sorted(stock, key=lambda u: u["expiry"]):
        if len(chosen) == qty:
            break
        if unit["expiry"] < today:
            continue
        if unit["group"] in COMPATIBLE[group]:
            chosen.append(unit["id"])
    return chosen
