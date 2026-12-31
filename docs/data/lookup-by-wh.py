from collections import Counter, defaultdict
from itertools import permutations

rows = [("ST-15", 27), ("ST-20", 36), ("ST-25", 45),
        ("ST-30", 54), ("ST-40", 72), ("ST-50", 90),
        ("ST-60", 108), ("TH-69966", 90)]

kept = Counter()
for order in permutations(rows):
    by_wh = {wh: model for model, wh in order}
    assert len(by_wh) == 7
    kept[by_wh[90]] += 1
print(kept)

candidates = defaultdict(list)
for model, wh in rows:
    candidates[wh].append(model)
assert sum(map(len, candidates.values())) == len(rows)
print(candidates[90])
