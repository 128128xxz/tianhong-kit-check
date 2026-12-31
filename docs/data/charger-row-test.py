from decimal import Decimal as D
from itertools import permutations
from collections import Counter

items = {"6530 DC": ("21", "1.5"), "18 V slide": ("21", "4"),
         "EA048-21500-220024DU": ("21.5", "2.2")}
def watts(rows):
    return {k: D(v)*D(a) for k, (v, a) in rows.items()}

target = watts(items)
assert target == {"6530 DC": D("31.5"), "18 V slide": D("84"),
                  "EA048-21500-220024DU": D("47.3")}
def test(assignments):
    return Counter((sorted(watts(rows).values()) == sorted(target.values()),
                    watts(rows) == target) for rows in assignments)

def paired():
    for order in permutations(items.values()):
        yield dict(zip(items, order))
def current_only():
    for amps in permutations([i[1] for i in items.values()]):
        yield {k: (items[k][0],a) for k,a in zip(items,amps)}
print(target)
print(test(paired()), test(current_only()))
assert test(paired()) == {(True,True): 1, (True,False): 5}
assert test(current_only()) == {(True,True): 1, (True,False): 1, (False,False): 4}
