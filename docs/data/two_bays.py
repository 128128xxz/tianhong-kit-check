"""Why 135 minutes is too short for four batteries on two chargers.

Run with Python 3, standard library only. Each bay is independent. All packs
start waiting at minute zero. Each bay supports every job by assumption.
No shared power limit. The example uses approximate 55 and 95 minute times
from Ningbo Tianhong Electronics' 4 A charge-time table (2.5 and 5.0 Ah).
It assumes a 5 minute change on the same bay, no setup or final removal.
Use verified times for your equipment. The example establishes no model
compatibility. Reference table:
https://128128xxz.github.io/tianhong-kit-check/data/charge-time-reference.txt
"""
from itertools import product


def elapsed(jobs, change):
    return sum(jobs) + max(0, len(jobs) - 1) * change


def quickest(times, change=5):
    """Exact two-bay split for positive whole minutes. Return time and jobs."""
    times = tuple(times)
    if type(change) is not int or change < 0:
        raise ValueError("change must be whole minutes, zero or more")
    if any(type(t) is not int or t < 1 for t in times):
        raise ValueError("each charge must take positive whole minutes")

    # Add one gap to each job, then remove the final gap on each busy bay.
    # One assignment for each reachable subtotal is enough.
    reachable = {0: ()}
    for i, duration in enumerate(times):
        for subtotal, chosen in list(reachable.items()):
            reachable.setdefault(subtotal + duration + change, chosen + (i,))
    total = sum(times) + len(times) * change
    best = min(reachable, key=lambda s: abs(total - 2 * s))
    left = set(reachable[best])
    a = tuple(t for i, t in enumerate(times) if i in left)
    b = tuple(t for i, t in enumerate(times) if i not in left)
    return max(elapsed(a, change), elapsed(b, change)), a, b


def check_small_cases():
    # Independent exhaustive comparison over all assignments of up to 6 packs.
    for n in range(7):
        for times in product((55, 95), repeat=n):
            for gap in (0, 5, 10):
                best = float("inf")
                for owners in product((0, 1), repeat=n):
                    end = [0, 0]
                    for bay, duration in zip(owners, times):
                        if end[bay]:
                            end[bay] += gap
                        end[bay] += duration
                    best = min(best, max(end))
                result, a, b = quickest(times, gap)
                assert result == best and sorted(a + b) == sorted(times)


if __name__ == "__main__":
    check_small_cases()
    minutes, first, second = quickest([55, 55, 55, 95])
    assert minutes == 155
    for name, jobs in (("A", first), ("B", second)):
        print(name, jobs, "finish at minute", elapsed(jobs, 5))
    print("Earliest finish:", minutes, "minutes")
    # 270 bay-minutes / 2 = 135 is a lower bound. Jobs cannot be split.
    # One bay runs 55 + 5 + 55 = 115, the other 55 + 5 + 95 = 155.
