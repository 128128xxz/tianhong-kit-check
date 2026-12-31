import csv
from decimal import Decimal as D

rated = {
    "ST-15": "1.5", "ST-20": "2.0", "ST-25": "2.5",
    "ST-30": "3.0", "ST-40": "4.0", "ST-50": "5.0", "ST-60": "6.0"
}

with open("quote.csv", encoding="utf-8-sig", newline="") as data:
    for row in csv.DictReader(data):
        model = row["model"].strip().upper()
        try:
            v, ah, wh = (D(row[k]) for k in
                         ("voltage_V", "capacity_Ah", "energy_Wh"))
            if not all(x.is_finite() and x > 0 for x in (v, ah, wh)):
                raise ValueError
            math_ok = v * ah == wh
        except (ArithmeticError, ValueError):
            print(row["line"], "数值待核")
            continue
        if model not in rated:
            status = "型号待核"
        elif (v, ah) == (D("18"), D(rated[model])):
            status = "规格相符"
        else:
            status = "型号与参数不符"
        print(row["line"], "算式相符" if math_ok else "Wh 待核", status)
