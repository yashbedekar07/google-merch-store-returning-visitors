"""Streamlit dashboard for the capstone: Turning Returning Visitors into Buyers.

Reads only the derived outputs the notebook already computed and checked
(capstone_data/outputs/tables, capstone_data/outputs/figures) -- never the
raw course data pack, which stays local per the course's data-use rules.
"""

import pandas as pd
import streamlit as st

OUT = "capstone_data/outputs/"
TABLES = OUT + "tables/"
FIG = OUT + "figures/"

NAVY, ORANGE, BLUE, AQUA, GREY = "#16243A", "#F47230", "#257DE0", "#00B894", "#9AA7B7"

st.set_page_config(
    page_title="Google Merchandise Store - Returning Visitors",
    page_icon="📈",
    layout="wide",
)


@st.cache_data
def load_table(name, **kwargs):
    return pd.read_csv(TABLES + name, **kwargs)


report_numbers = load_table("report_numbers.csv")


def metric_from_report(label, fmt="{}"):
    row = report_numbers.loc[report_numbers["figure"] == label]
    if row.empty:
        return "n/a"
    val = row["value"].iloc[0]
    try:
        return fmt.format(float(val))
    except (TypeError, ValueError):
        return str(val)


st.title("Turning Returning Visitors into Buyers")
st.caption(
    "Marketing Analytics capstone · Section 90, Team 2 · Google Merchandise Store "
    "(GA4 sample dataset, Nov 2020 - Jan 2021)"
)

col1, col2, col3, col4 = st.columns(4)
col1.metric(
    "Never-bought-returner conversion",
    metric_from_report("Never-bought-returner conversion, baseline (%)", "{:.2f}%"),
    help="Visits by returning users who have never purchased before, that convert on this visit.",
)
col2.metric(
    "12-month target (same relative lift)",
    metric_from_report("Proposed 12-month target, option 2 - same relative lift (%)", "{:.2f}%"),
)
col3.metric(
    "Never-bought returners reached so far",
    metric_from_report("Check-in: never-bought returners, people", "{:,.0f}"),
)
col4.metric(
    "Reach cart or later (cumulative)",
    "3,480 people",
    help="Section B check-in funnel, cumulative count.",
)

st.divider()

tab_overview, tab_funnel, tab_segments, tab_channels, tab_measure, tab_about = st.tabs(
    ["Overview", "Check-in funnel", "Segments", "Channels & budget", "Measurement plan", "About & data"]
)

with tab_overview:
    st.subheader("Why we fixed the north-star metric")
    st.markdown(
        "The team's original north star counted *all* returning visits, including past buyers "
        "coming back to buy again. The professor's feedback asked us to isolate conversion for "
        "**never-bought returners** specifically, since that is our actual focus."
    )
    c1, c2 = st.columns(2)
    with c1:
        st.image(FIG + "fig_never_bought_vs_north_star.png", use_container_width=True)
    with c2:
        st.image(FIG + "fig_north_star.png", use_container_width=True)
    st.markdown("**Two ways to set the 12-month target** (both reach the same team ambition, expressed differently):")
    st.dataframe(load_table("target_options.csv"), use_container_width=True, hide_index=True)

with tab_funnel:
    st.subheader("Session 11 check-in: funnel of never-bought returners")
    st.markdown(
        "Counted in **people**, cumulative: a person who reached checkout also counts toward "
        "every earlier step, so the steps never increase moving down the funnel."
    )
    st.image(FIG + "fig_checkin_funnel.png", use_container_width=True)
    funnel = load_table("checkin_funnel_people_and_visits.csv")
    funnel = funnel.rename(columns={funnel.columns[0]: "step"})
    st.dataframe(funnel, use_container_width=True, hide_index=True)
    biggest_drop = metric_from_report("Check-in: biggest funnel drop")
    st.info(f"Biggest drop-off: **{biggest_drop}**")

with tab_segments:
    st.subheader("Who we're targeting")
    c1, c2 = st.columns(2)
    with c1:
        st.markdown("**RFM clusters of buyers** (repeat-purchase value)")
        st.image(FIG + "fig_rfm_clusters.png", use_container_width=True)
        st.image(FIG + "fig_rfm_elbow_silhouette.png", use_container_width=True)
        st.dataframe(load_table("rfm_clusters.csv"), use_container_width=True, hide_index=True)
    with c2:
        st.markdown("**Funnel-depth segments of never-bought returners**")
        st.image(FIG + "fig_segment_value.png", use_container_width=True)
        st.dataframe(load_table("segment_value.csv"), use_container_width=True, hide_index=True)

with tab_channels:
    st.subheader("Budget, built bottom-up from a stated cost-per-person assumption")
    budget = load_table("budget_plan.csv")
    st.dataframe(budget, use_container_width=True, hide_index=True)
    st.bar_chart(budget.set_index("segment")["monthly_budget_usd"], color=ORANGE)

    c1, c2 = st.columns(2)
    with c1:
        st.markdown("**ROI scenarios** (low / base / high uplift)")
        roi = load_table("roi_scenarios.csv")
        roi = roi.rename(columns={roi.columns[0]: "scenario"})
        st.dataframe(roi, use_container_width=True, hide_index=True)
    with c2:
        st.markdown("**Break-even uplift & headroom ratio**")
        breakeven = load_table("breakeven_uplift.csv")
        breakeven = breakeven.rename(columns={breakeven.columns[0]: "segment"})
        st.dataframe(breakeven, use_container_width=True, hide_index=True)
    st.caption(
        "Headroom ratio = assumed uplift / break-even uplift. Checkout abandoners have the "
        "smallest ratio *and* the largest budget share, so they carry the most risk if the "
        "uplift assumption is wrong -- which is why Experiment 1 targets them first."
    )

with tab_measure:
    st.subheader("Time-to-purchase and weekday patterns")
    c1, c2 = st.columns(2)
    with c1:
        st.image(FIG + "fig_weekday_conversion.png", use_container_width=True)
    with c2:
        st.image(FIG + "fig_time_to_purchase.png", use_container_width=True)

    st.subheader("Test-and-learn roadmap")
    experiments = load_table("experiments.csv")
    st.dataframe(experiments, use_container_width=True, hide_index=True)

with tab_about:
    st.subheader("Data protection & ethics")
    st.dataframe(load_table("ethics_table.csv"), use_container_width=True, hide_index=True)

    st.subheader("Decision log")
    st.dataframe(load_table("decision_log.csv"), use_container_width=True, hide_index=True)

    st.subheader("Data source")
    st.markdown(
        "Google Analytics 4 sample dataset for the Google Merchandise Store "
        "(Google, BigQuery public datasets), 1 Nov 2020 - 31 Jan 2021. "
        "This dashboard shows only the aggregated results computed in "
        "`Capstone_Final_Notebook.ipynb` -- the raw data pack is not published here, "
        "per the course's data-use terms."
    )
