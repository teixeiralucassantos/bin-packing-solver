# bin-packing-solver

A bin packing solver - built entirely from scratch - packs items
into the fewest fixed-capacity bins possible, via the fast first-
fit-decreasing heuristic for everyday use, plus an exact branch-
and-bound search (for small item counts) that proves the true
minimum bin count so the heuristic's result can be checked against it.

## Decisions worth knowing

- **Items are sorted largest-first before placing them**: placing
  items in arrival order can waste space - a large item placed last
  might not fit anywhere, forcing a whole new bin. Sorting largest-
  first means the hardest-to-place items get first claim on
  remaining space, which is why this heuristic reliably beats
  first-fit on arrival order.
- **First-fit-decreasing isn't guaranteed optimal**: bin packing is
  NP-hard, and FFD is a well-known heuristic provably never worse
  than 11/9 times the true optimal - but "never much worse" isn't
  "always optimal." `solve_exact` exists specifically so the
  heuristic's result can be directly checked, not just assumed good.
- **Branch-and-bound prunes on a lower bound, not exhaustive
  enumeration**: `solve_exact` abandons any partial assignment the
  moment its bin count reaches the best found so far, since adding
  more items can only ever need as many or more bins - this is what
  keeps the exact search practical for small instances.

## Usage

```python
from bin_packing_solver import first_fit_decreasing, solve_exact

bins = first_fit_decreasing(items, bin_capacity=100)
optimal_count = solve_exact(items, bin_capacity=100)  # small instances only
```

## Tests

`pytest` (5 tests, including a cross-check against the exact
solver on 20 small random instances) plus an end-to-end demo:
packing a 12-item shipping order and a near-perfect-fit instance,
both compared directly against the proven optimal.

- `test_never_finds_fewer_bins_than_first_fit_decreasing_uses` is
  the strongest available correctness check - the proven optimal
  bin count can never exceed what the heuristic found, since the
  heuristic's own packing is itself a valid (if not necessarily
  optimal) solution.

## Known limitations

- `solve_exact` is only practical for small item counts (bin
  packing is NP-hard); it isn't meant to replace the heuristic for
  any realistically sized real-world order.
- Only models 1-dimensional bin packing by total size, not 2D/3D
  packing where item shape and orientation also matter.
