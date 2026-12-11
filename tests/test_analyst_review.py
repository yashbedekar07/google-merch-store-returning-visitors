"""Regression tests for the analyst-review fixes (branch fix/analyst-review).

These check the notebook's regenerated output tables directly, so a future
notebook run that reintroduces one of the bugs this review fixed (wrong
quarterly denominator, revenue-based seasonal index applied to a conversion
rate, unreachable budget math, etc.) fails the test suite instead of silently
shipping a wrong number.
"""

import pandas as pd

from src.dashboard.config import TABLES_DIR


def _report_value(label: str) -> float:
    report_numbers = pd.read_csv(TABLES_DIR / "report_numbers.csv")
    row = report_numbers.loc[report_numbers["figure"] == label]
    assert not row.empty, f"report_numbers.csv is missing the figure {label!r}"
    return float(row["value"].iloc[0])


def test_proposed_target_option_1_is_about_3_3_not_4_4():
    # Fix 1: len(nbr_visits) is already a quarterly total; dividing it by 3 again
    # (the original bug) inflated the lift three-fold and gave a 4.4% target.
    target = _report_value("Proposed 12-month target, option 1 - same extra volume (%)")
    assert 3.2 <= target <= 3.4, f"expected ~3.3%, got {target}"
