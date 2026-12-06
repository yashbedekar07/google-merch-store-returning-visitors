"""Tests for the report-number lookup helper and the expected output tables."""

import pandas as pd

from src.dashboard.config import TABLES_DIR
from src.dashboard.data import metric_from_report

EXPECTED_TABLES = {
    "report_numbers.csv",
    "checkin_funnel_people_and_visits.csv",
    "rfm_clusters.csv",
    "segment_value.csv",
    "budget_plan.csv",
    "roi_scenarios.csv",
    "breakeven_uplift.csv",
    "weekday_conversion.csv",
    "experiments.csv",
    "ethics_table.csv",
    "decision_log.csv",
}


def test_metric_from_report_formats_a_known_value():
    report_numbers = pd.DataFrame({"figure": ["Example metric (%)"], "value": [2.82]})
    assert metric_from_report(report_numbers, "Example metric (%)", "{:.2f}%") == "2.82%"


def test_metric_from_report_returns_na_for_a_missing_label():
    report_numbers = pd.DataFrame({"figure": ["Example metric (%)"], "value": [2.82]})
    assert metric_from_report(report_numbers, "Does not exist") == "n/a"


def test_tables_directory_has_every_table_the_dashboard_reads():
    present = {p.name for p in TABLES_DIR.glob("*.csv")}
    missing = EXPECTED_TABLES - present
    assert not missing, f"Missing expected output tables: {missing}"
