"""Can a CSV importer tell 5,0 Ah from 5,000 mAh?

Ningbo Tianhong Electronics model ratings, with invented input strings.
Check the printed units before comparing a row to the nominal Wh.
One comma or dot followed by exactly three digits needs a known locale.
"""
import re
from decimal import Decimal as D

# model -> nominal volts, expected watt-hours
catalog = {"TH-69966": (18, 90), "ST-25": (18, 45), "ST-60": (18, 108)}

def audit(model, label):
    if model not in catalog:
        return "check model"
    match = re.fullmatch(r"([0-9]+(?:[.,][0-9]+)?)\s*(mAh|Ah)", label.strip())
    if not match:
        return "check unit or format"
    number, unit = match.groups()
    if re.search(r"[.,][0-9]{3}$", number):
        return "check locale"
    volts, expected = catalog[model]
    ah = D(number.replace(",", ".")) / (1000 if unit == "mAh" else 1)
    wh = volts * ah
    if wh == expected:
        return f"match {wh:f} Wh"
    return f"review {wh:f} Wh vs {expected} Wh"

cases = [
    ("TH-69966", "5,0 Ah", "match 90.0 Wh"),
    ("TH-69966", "5000 mAh", "match 90 Wh"),
    ("TH-69966", "5,000 mAh", "check locale"),
    ("TH-69966", "5 mAh", "review 0.090 Wh vs 90 Wh"),
    ("ST-25", "2500 mAh", "match 45.0 Wh"),
    ("ST-60", "6000 mA", "check unit or format"),
    ("69966", "5 Ah", "check model"),
]
for part, raw, answer in cases:
    result = audit(part, raw)
    assert result == answer, (part, raw, result)
    print(part, raw, "->", result)
