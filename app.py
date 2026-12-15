"""Entry point for the capstone dashboard: Turning Returning Visitors into Buyers.

Run with: streamlit run app.py

This file only wires together page config, global styles, the four headline
KPI cards, and the six tabs. The actual page config, styling, cached data
access, chart builders, and per-tab layouts live in src/dashboard/ -- see
that package for the pieces this file assembles.
"""

import streamlit as st

from src.dashboard.components import kpi_card
from src.dashboard.config import AQUA, BLUE, NAVY, ORANGE, PAGE_CONFIG, TAB_LABELS
from src.dashboard.data import load_report_numbers, metric_from_report
from src.dashboard.styles import inject_global_styles
from src.dashboard.tabs import about, budget, funnel, measurement, overview, segments

st.set_page_config(**PAGE_CONFIG)
inject_global_styles()

report_numbers = load_report_numbers()

st.markdown(
    """
    <div class="hero">
        <div class="eyebrow">Marketing Analytics Capstone &middot; Section 90, Team 2</div>
        <h1>Turning Returning Visitors into Buyers</h1>
        <p>Google Merchandise Store &middot; GA4 sample dataset, Nov 2020 - Jan 2021</p>
        <div class="chips">
            <span class="chip">Python</span><span class="chip">pandas</span>
            <span class="chip">scikit-learn</span><span class="chip">statsmodels</span>
            <span class="chip">Streamlit</span>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

k1, k2, k3, k4 = st.columns(4)
kpi_card(
    k1, "Never-bought-returner conversion",
    metric_from_report(report_numbers, "Never-bought-returner conversion, baseline (%)", "{:.2f}%"),
    "vs. 3.1% for all returning visits (old metric)", accent=ORANGE,
)
kpi_card(
    k2, "12-month target",
    metric_from_report(report_numbers, "Proposed 12-month target, option 1 - same extra volume (%)", "{:.2f}%"),
    "both targeting methods now agree closely; recommended as the single target", accent=BLUE,
)
kpi_card(
    k3, "Never-bought returners reached",
    metric_from_report(
        report_numbers,
        "Check-in: lifetime never-buyers with a return visit, people [CHECKIN_PEOPLE] (count)",
        "{:,.0f}",
    ),
    "counted in people, Session 11 check-in", accent=AQUA,
)
kpi_card(
    k4, "Reached cart or later",
    metric_from_report(report_numbers, "Nearly buyers (cart or checkout abandoners), people", "{:,.0f}"),
    "people, cumulative -- the highest-value target group", accent=NAVY,
)

st.write("")

tabs = st.tabs(TAB_LABELS)
with tabs[0]:
    overview.render(report_numbers)
with tabs[1]:
    funnel.render(report_numbers)
with tabs[2]:
    segments.render()
with tabs[3]:
    budget.render(report_numbers)
with tabs[4]:
    measurement.render()
with tabs[5]:
    about.render()
