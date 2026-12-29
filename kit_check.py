"""Reconcile one kit design against local CSV receipts, using only model IDs and counts.

Example:
    python3 kit_check.py examples/order.csv examples/received.csv --kits 24
    python3 kit_check.py examples/order.csv examples/received.csv --kits 24 --json

CSV headers: model,per_kit (order) and model,quantity (receipts). Save as UTF-8.
Preserve leading zeros in model IDs. Only surrounding whitespace is ignored.
Each receipt row is additive. Use a zero quantity to record an empty delivery.
The example's UNLISTED-21V-4A-CRADLE is a warehouse placeholder for two
unmatched items, not a manufacturer's model number.
"""

import argparse
import csv
import json
from pathlib import Path
import re
import sys


def count(value, *, minimum=1):
    """Reject signs, decimal notation and locale-specific number separators."""
    value = value.strip()
    if not re.fullmatch(r"[0-9]+", value) or len(value) > 18 or int(value) < minimum:
        kind = "positive" if minimum else "non-negative"
        raise ValueError(f"expected a {kind} whole number of up to 18 digits")
    return int(value)


def read_counts(path, *, order):
    """Validate a CSV and aggregate identical receipt IDs in first-seen order."""
    column = "per_kit" if order else "quantity"
    totals = {}
    with Path(path).open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.reader(stream, strict=True)
        try:
            header = next(reader, None)
            if header != ["model", column]:
                raise ValueError(f"expected header model,{column}")
            for row in reader:
                if len(row) != 2:
                    raise ValueError("expected two columns, with no blank rows")
                if any(ord(ch) < 32 or ord(ch) == 127 for ch in row[0]):
                    raise ValueError("model must not contain control characters")
                model = row[0].strip()
                if not model:
                    raise ValueError("missing model")
                if order and model in totals:
                    raise ValueError(f"duplicate order model {model!r}")
                units = count(row[1], minimum=1 if order else 0)
                totals[model] = totals.get(model, 0) + units
            if not totals:
                raise ValueError("expected at least one data row")
        except (csv.Error, ValueError) as error:
            raise ValueError(f"{path}, line {max(1, reader.line_num)}: {error}") from error
    return totals


def reconcile(order, received, kits):
    """Compute the number of ordered kits covered by the aggregate stock."""
    items = []
    complete = kits
    for model, per_kit in order.items():
        required = per_kit * kits
        actual = received.get(model, 0)
        complete = min(complete, actual // per_kit)
        items.append({
            "model": model,
            "per_kit": per_kit,
            "required": required,
            "received": actual,
            "short": max(0, required - actual),
            "extra": max(0, actual - required),
        })
    unexpected = [{"model": model, "received": amount}
                  for model, amount in received.items() if model not in order and amount]
    return {
        "planned_kits": kits,
        "complete_kits": complete,
        "outstanding_kits": kits - complete,
        "items": items,
        "unexpected": unexpected,
    }


def report(result):
    print(f"Complete kits by model count: {result['complete_kits']} of {result['planned_kits']}")
    print(f"Outstanding kits: {result['outstanding_kits']}")
    print("\nOrdered models")
    for item in result["items"]:
        print("  {model}  |  {per_kit} per kit  |  required {required}  |  received {received}"
              "  |  short {short}  |  extra {extra}".format(**item))
    print("\nUnexpected models")
    if not result["unexpected"]:
        print("  None")
    for item in result["unexpected"]:
        print("  {model}  |  received {received}".format(**item))
    print("\nReceipts are pooled. Complete kits are capped at the planned quantity.")
    print("Verify carton contents, component compatibility and condition separately.")


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Count complete kits by exact model ID. No compatibility checks.",
        epilog="Use UTF-8 CSV. Keep the header order shown. Repeated receipt rows are summed.",
    )
    parser.add_argument("order", type=Path, help="order CSV: model,per_kit")
    parser.add_argument("received", type=Path, help="receipt CSV: model,quantity")
    parser.add_argument("--kits", required=True, help="planned number of kits (positive integer)")
    parser.add_argument("--json", action="store_true", help="print JSON instead of a text report")
    args = parser.parse_args(argv)
    try:
        kits = count(args.kits)
    except ValueError as error:
        parser.error(f"--kits: {error}")
    try:
        order = read_counts(args.order, order=True)
        received = read_counts(args.received, order=False)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    result = reconcile(order, received, kits)
    if args.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        report(result)
    return 0


if __name__ == "__main__":
    sys.exit(main())
