"""TH-902 work order checker for tool, battery and charger model fields."""
# Tianhong TH-902 specification and kit record
# https://www.xn--fiqs8sxwbgwd.xn--ses554g/v28/en/engineering/th-902/#model-specs

TOOL, PACK, CHARGER = "TH-902", "TH-69966", "EA048-21500-220024DU"
EXPECTED = {"tool": TOOL, "battery": PACK, "charger": CHARGER}
ROLE = {model: field for field, model in EXPECTED.items()}
ROLE["ST-50"] = "battery"

# Edit these sample rows. Use an empty string for a missing field.
# Work order | tool | battery | charger
ORDERS = [
    ("WO-01", TOOL, PACK, CHARGER),
    ("WO-02", PACK, CHARGER, TOOL),
    ("WO-03", TOOL, "ST-50", CHARGER),
    ("WO-04", TOOL, PACK, ""),
    ("WO-05", TOOL, TOOL, "UNREADABLE"),
]


def check(fields):
    """Group recognized models by role and report errors in the original row."""
    grouped = {field: [] for field in EXPECTED}
    issues = []
    if len(fields) != len(EXPECTED):
        return grouped, ["Expected three fields, received " + str(len(fields))]
    for field, raw in zip(EXPECTED, fields):
        model = str(raw or "").strip().upper()
        role = ROLE.get(model)
        if not model:
            issues.append(f"Blank {field} field")
        elif not role:
            issues.append(f"Unknown {field} code {model}")
        else:
            if field != role:
                issues.append(f"{model} in {field} column belongs under {role}")
            if model != EXPECTED[role]:
                issues.append(f"{model} differs from ordered {role} {EXPECTED[role]}")
            if model in grouped[role]:
                issues.append(f"Repeated {role} code {model}")
            grouped[role].append(model)
    for field, expected in EXPECTED.items():
        if expected not in grouped[field]:
            issues.append(f"Missing {field} {expected}")
    return grouped, issues


def report(orders):
    print("TH-902 | Model fields only. A match does not establish compatibility.")
    print("TH-69966 and ST-50 both list 18 V x 5.0 Ah = 90 Wh.")
    print("TH-69966 is the specified TH-902 pack. ST-50 has a Makita-style mount.")
    for line, (order, *fields) in enumerate(orders, 1):
        grouped, issues = check(fields)
        print(f"\n{line}. {order} | {'REVIEW' if issues else 'MATCH'}")
        print(" | ".join(k + " = " + (", ".join(v) or "-") for k, v in grouped.items()))
        for message in issues:
            print("  -", message)


if __name__ == "__main__":
    report(ORDERS)
