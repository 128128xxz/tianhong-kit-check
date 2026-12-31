# Four positive line counts summing to 36. The first two share lot A.
from itertools import combinations
from collections import Counter
import sqlite3
from pathlib import Path

def trays(q):
    return (q + 11) // 12

sql = Path(__file__).with_name("tray.sql").read_text()
query = sql.replace("('A',13), ('A',12), ('B',3), ('B',8)",
                    "('A',?), ('A',?), ('B',?), ('B',?)")
db = sqlite3.connect(":memory:")
cases = Counter()
for i, j, k in combinations(range(1, 36), 3):
    lines = (i, j-i, k-j, 36-k)
    by_lot = trays(j) + trays(36-j)
    by_row = sum(map(trays, lines))
    result = db.execute(query, lines).fetchall()
    assert sum(row[2] for row in result) == by_lot
    assert sum(row[4] for row in result) == by_row
    cases[by_lot, by_row] += 1
print("Total", sum(cases.values()))
print("Pooled total undercounts", sum(n for (a,b),n in cases.items() if a>3))
print("Line rounding overcounts", sum(n for (a,b),n in cases.items() if b>a))
print("Both miss",sum(n for (a,b),n in cases.items() if 3<a<b))
print(sorted(cases.items()))
