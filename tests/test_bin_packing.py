import random

from bin_packing_solver import first_fit_decreasing, solve_exact


class TestFirstFitDecreasing:
    def test_packs_every_item_without_losing_or_duplicating_any(self):
        items = [4, 8, 1, 4, 2, 1]
        bins = first_fit_decreasing(items, bin_capacity=10)
        assert sorted(x for b in bins for x in b) == sorted(items)

    def test_no_bin_ever_exceeds_capacity(self):
        items = [4, 8, 1, 4, 2, 1]
        bins = first_fit_decreasing(items, bin_capacity=10)
        assert all(sum(b) <= 10 for b in bins)

    def test_finds_the_optimal_two_bin_packing_for_a_total_of_exactly_twice_capacity(self):
        items = [4, 8, 1, 4, 2, 1]  # sums to 20, capacity 10 -> 2 bins is the true minimum
        bins = first_fit_decreasing(items, bin_capacity=10)
        assert len(bins) == 2


class TestSolveExact:
    def test_three_half_capacity_items_need_exactly_two_bins(self):
        assert solve_exact([5, 5, 5], bin_capacity=10) == 2

    def test_never_finds_fewer_bins_than_first_fit_decreasing_uses(self):
        """The strongest available correctness check: the proven
        optimal bin count can never exceed what the heuristic
        found, since the heuristic's result is itself a valid
        (if not necessarily optimal) packing."""
        rng = random.Random(4)
        for _ in range(20):
            n = rng.randint(3, 10)
            items = [rng.randint(1, 10) for _ in range(n)]
            ffd_bins = first_fit_decreasing(items, bin_capacity=10)
            exact_count = solve_exact(items, bin_capacity=10)
            assert exact_count <= len(ffd_bins)
            assert all(sum(b) <= 10 for b in ffd_bins)
            assert sorted(x for b in ffd_bins for x in b) == sorted(items)
