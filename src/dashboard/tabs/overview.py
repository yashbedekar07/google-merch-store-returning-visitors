"""Overview tab: why the north-star metric changed, and the two new targets."""

import pandas as pd
import streamlit as st

from ..charts import build_monthly_trend_chart, build_target_options_chart
from ..components import finding, section_header
from ..data import metric_from_report

CHART_CONFIG = {"displayModeBar": False}

# Verified aggregate monthly series (Capstone_Final_Notebook.ipynb, Section A) --
# an aggregate percentage recomputed from the notebook, not a raw data export.
MONTHS = ["Nov 2020", "Dec 2020", "Jan 2021"]
ALL_RETURNING = [2.86, 3.87, 2.45]
NEVER_BOUGHT = [2.72, 3.45, 2.19]


def render(report_numbers: pd.DataFrame) -> None:
    section_header(
        "Why we fixed the north-star metric",
        "The team's original north star counted <i>all</i> returning visits, "
        "including past buyers coming back to buy again. The professor's feedback asked us to "
        "isolate conversion for <b>never-bought returners</b> specifically, since that is our "
        "actual focus.",
    )

    col1, col2 = st.columns([3, 2])
    with col1:
        fig = build_monthly_trend_chart(MONTHS, ALL_RETURNING, NEVER_BOUGHT)
        st.plotly_chart(fig, use_container_width=True, config=CHART_CONFIG)
    with col2:
        baseline = metric_from_report(report_numbers, "Never-bought-returner conversion, baseline (%)")
        opt1 = metric_from_report(report_numbers, "Proposed 12-month target, option 1 - same extra volume (%)")
        opt2 = metric_from_report(report_numbers, "Proposed 12-month target, option 2 - same relative lift (%)")
        fig2 = build_target_options_chart(baseline, opt1, opt2)
        st.plotly_chart(fig2, use_container_width=True, config=CHART_CONFIG)
        st.caption("Option 1: same extra volume as the north star. Option 2: same relative lift.")

    finding(
        "<b>What this means:</b> the never-bought-returner rate (2.82%) is lower than the old "
        "north star (3.1%), because that number also counted past buyers coming back -- who "
        "convert far higher. Two honest targets follow from the fix, rather than one number we "
        "happened to like."
    )
