"""A bin packing solver - built from scratch - packs items into the
fewest fixed-capacity bins possible, via the fast first-fit-
decreasing heuristic for everyday use, plus an exact branch-and-
bound search (for small item counts) that proves the true minimum
bin count so the heuristic's result can be checked against it.

## Why items are sorted largest-first before placing them

Placing items in whatever order they arrive can waste a lot of
space - a large item placed last might not fit in any bin with
room left, forcing a whole new bin for something that would have
fit easily if placed first. Sorting items largest-first (the
"decreasing" in first-fit-decreasing) means the hardest-to-place
items get first claim on the remaining space in each bin, which is
exactly why this heuristic reliably beats first-fit on arrival order.

## Why first-fit-decreasing isn't guaranteed to use the fewest
possible bins

Bin packing is NP-hard: there's no known fast way to always find
the true minimum number of bins for every possible input. First-fit
-decreasing is a well-known, fast heuristic that's provably never
worse than 11/9 times the true optimal bin count, but "never much
worse" isn't "always optimal" - which is exactly why this module
also includes `solve_exact`, an actual branch-and-bound search, so
the heuristic's result can be directly checked against the true
minimum on small enough inputs rather than just assumed to be good.

## Why the branch-and-bound search prunes on a lower bound, not
just exhaustive enumeration

Trying every way to distribute items into bins is astronomically
slow even for a dozen items. `solve_exact` instead tracks the best
bin count found so far and abandons any partial assignment the
moment the number of bins already used reaches that count - since
adding more items can only ever need as many or more bins, there's
no way continuing down that branch could still beat the best found
so far. This pruning is what keeps the exact search practical for
the small instances it's actually used on.
"""

from __future__ import annotations

__all__ = ["first_fit_decreasing", "solve_exact"]


def first_fit_decreasing(items, bin_capacity):
    """Packs `items` (a list of sizes) into the fewest bins of
    `bin_capacity` found by sorting items largest-first and placing
    each into the first bin with enough remaining room, opening a
    new bin only when none fits. Returns the list of bins, each a
    list of item sizes."""
    bins = []
    remaining = []

    for item in sorted(items, reverse=True):
        placed = False
        for i, room in enumerate(remaining):
            if item <= room:
                bins[i].append(item)
                remaining[i] -= item
                placed = True
                break
        if not placed:
            bins.append([item])
            remaining.append(bin_capacity - item)

    return bins


def solve_exact(items, bin_capacity):
    """Returns the provably minimum number of bins needed to pack
    `items`, found by branch-and-bound search. Only practical for
    small item counts."""
    items = sorted(items, reverse=True)
    n = len(items)
    best = [n]  # worst case: one bin per item

    def backtrack(index, bin_loads):
        if len(bin_loads) >= best[0]:
            return
        if index == n:
            best[0] = min(best[0], len(bin_loads))
            return

        item = items[index]
        seen_loads = set()
        for i, load in enumerate(bin_loads):
            if load + item <= bin_capacity and load not in seen_loads:
                seen_loads.add(load)
                bin_loads[i] += item
                backtrack(index + 1, bin_loads)
                bin_loads[i] -= item

        if len(bin_loads) < best[0]:
            bin_loads.append(item)
            backtrack(index + 1, bin_loads)
            bin_loads.pop()

    backtrack(0, [])
    return best[0]
