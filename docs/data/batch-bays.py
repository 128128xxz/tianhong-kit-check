"""Batch capacity audit. Run with Python 3. No third-party packages."""
from collections import Counter
from itertools import product

def up(n, d):
    return (n + d - 1) // d

def simulate(n, charge, gap, deadline):
    # Assign identical jobs to the first available station.
    for bays in range(1, n + 1):
        ready = [0] * bays
        for job in range(n):
            i = ready.index(min(ready))
            finish = ready[i] + charge
            if finish > deadline:
                break
            ready[i] = finish + gap
        else:
            return bays
    return None

def count(n, charge, gap, deadline):
    slots = (deadline + gap) // (charge + gap)
    return up(n, slots) if slots else None

def pooled(n, charge, gap, deadline):
    # Assumes capacity is divisible across bays, with one final gap waived per bay.
    return up(n * (charge + gap), deadline + gap)

def trial():
    cases = Counter()
    for n, charge, gap, deadline in product(range(1, 31), [55, 90, 95, 170],
                                          [0, 5, 10], [240, 360, 480, 600]):
        expected = count(n, charge, gap, deadline)
        assert simulate(n, charge, gap, deadline) == expected
        estimate = pooled(n, charge, gap, deadline)
        assert estimate <= expected
        cases[expected-estimate] += 1
    print('Grid size', sum(cases.values()), 'Shortfalls', sorted(cases.items()))
    print('Underestimates', sum(cases.values()) - cases[0])
    for t in (95,170):
        print(t, 'min', pooled(15,t,5,480), 'pooled vs',count(15,t,5,480),'whole-job bays')
    assert count(15,95,5,495)==3 and count(15,95,5,494)==4
    assert count(15,170,5,169) is None

if __name__ == '__main__':
    trial()
