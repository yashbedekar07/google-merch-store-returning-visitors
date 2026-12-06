"""Cached access to the notebook's derived output tables.

Reads only the aggregate tables the notebook already computed and checked
(capstone_data/outputs/tables) -- never raw or per-visit rows, which stay
local per the course's data-use rules.
"""

import pandas as pd
import streamlit as st

from .config import TABLES_DIR


@st.cache_data
def load_table(name: str, **kwargs) -> pd.DataFrame:
    """Load one CSV from capstone_data/outputs/tables, cached across reruns."""
    return pd.read_csv(TABLES_DIR / name, **kwargs)


@st.cache_data
def load_report_numbers() -> pd.DataFrame:
    """Load the notebook's single verified source of truth for headline figures."""
    return load_table("report_numbers.csv")


def metric_from_report(report_numbers: pd.DataFrame, label: str, fmt: str = "{}") -> str:
    """Look up one verified figure by its label in report_numbers.csv.

    Returns "n/a" if the label isn't found, so a renamed or missing figure
    fails visibly in the UI instead of crashing the whole page.
    """
    row = report_numbers.loc[report_numbers["figure"] == label]
    if row.empty:
        return "n/a"
    val = row["value"].iloc[0]
    try:
        return fmt.format(float(val))
    except (TypeError, ValueError):
        return str(val)
