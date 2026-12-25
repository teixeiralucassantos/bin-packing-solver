"""Bin packing via first-fit decreasing with exact branch-and-bound comparison, built from scratch."""

from .bin_packing import first_fit_decreasing, solve_exact

__version__ = "0.1.0"

__all__ = ["first_fit_decreasing", "solve_exact"]
