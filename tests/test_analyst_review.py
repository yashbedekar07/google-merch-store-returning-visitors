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


def test_monthly_targets_has_exactly_two_peak_months_matching_the_annual_average():
    # Fix 2: the original "peak" in m check matched every month (substring match against
    # "non-peak"), so all twelve were labelled peak. Only Nov and Dec should be peak, and
    # the 12-month average of the split must reproduce the annual target exactly.
    monthly = pd.read_csv(TABLES_DIR / "monthly_targets.csv")
    peak_months = monthly.loc[monthly["type"].str.startswith("peak"), "month"]
    assert set(peak_months) == {"Nov", "Dec"}, f"expected exactly Nov and Dec as peak, got {set(peak_months)}"

    annual_target = _report_value("Proposed 12-month target, option 1 - same extra volume (%)")
    assert abs(monthly["12mo_target_%"].mean() - annual_target) < 0.05, (
        f"12-month average target ({monthly['12mo_target_%'].mean():.2f}%) should match "
        f"the annual target ({annual_target}%)"
    )


def test_budget_is_sized_to_reachable_people_not_the_full_segment():
    # Fix 3: cost (and expected uplift) is only incurred for people we can actually reach
    # (ad_consent_rate / email_known_rate), so reachable_people must be <= people for every
    # segment, and strictly less for every segment that has a paid or email channel.
    budget = pd.read_csv(TABLES_DIR / "budget_plan.csv")
    assert (budget["reachable_people"] <= budget["people"]).all()
    paid = budget[budget["quarterly_cost_usd"] > 0]
    assert not paid.empty
    assert (paid["reachable_people"] < paid["people"]).all()
