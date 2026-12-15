"""Channels & budget tab: bottom-up monthly budget, ROI scenarios, break-even risk."""

import pandas as pd
import streamlit as st

from ..charts import build_budget_chart
from ..components import finding, section_header
from ..config import NAVY, SEGMENT_LABELS, SEGMENT_ORDER
from ..data import load_table, metric_from_report

CHART_CONFIG = {"displayModeBar": False}


def _riskiest_row_highlighter(min_ratio: float):
    """Build a Styler.apply function that shades the row with the smallest headroom ratio."""

    def _highlight(row):
        is_min = row["segment"] != "Total (blended)" and row["headroom_ratio"] == min_ratio
        return ["background-color: #FDEEE6" if is_min else "" for _ in row]

    return _highlight


def render(report_numbers: pd.DataFrame) -> None:
    section_header("Budget, built bottom-up from a stated cost-per-person assumption")

    budget = load_table("budget_plan.csv")
    budget["segment"] = pd.Categorical(budget["segment"], categories=SEGMENT_ORDER, ordered=True)
    budget = budget.sort_values("segment")

    col1, col2 = st.columns([3, 2])
    with col1:
        fig = build_budget_chart(budget)
        st.plotly_chart(fig, use_container_width=True, config=CHART_CONFIG)
    with col2:
        total_budget = metric_from_report(
            report_numbers, "Monthly budget, derived bottom-up + 20% contingency (USD)", "${:,.0f}"
        )
        st.markdown(
            f"""<div class="kpi" style="--accent:{NAVY}">
                   <div class="label"><span class="dot"></span>Total monthly budget</div>
                   <div class="value">{total_budget}</div>
                   <div class="sub">bottom-up + 20% contingency buffer</div>
               </div>""",
            unsafe_allow_html=True,
        )
        st.write("")
        budget_display = budget.assign(
            segment=budget["segment"].astype(str).map(SEGMENT_LABELS)
        )[["segment", "reachable_people", "monthly_budget_usd"]]
        st.dataframe(
            budget_display, use_container_width=True, hide_index=True,
            column_config={
                "segment": "Segment",
                "reachable_people": st.column_config.NumberColumn("Reachable", format="%d"),
                "monthly_budget_usd": st.column_config.NumberColumn("Budget/mo", format="$%d"),
            },
        )

    st.write("")
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("**ROI scenarios** (low / base / high uplift)")
        roi = load_table("roi_scenarios.csv")
        roi = roi.rename(columns={roi.columns[0]: "scenario"})
        roi_display = roi[["scenario", "extra_revenue_usd", "ROI_%"]]
        st.dataframe(
            roi_display, use_container_width=True, hide_index=True,
            column_config={
                "scenario": "Scenario",
                "extra_revenue_usd": st.column_config.NumberColumn("Extra revenue/qtr", format="$%d"),
                "ROI_%": st.column_config.ProgressColumn("ROI", format="%.0f%%", min_value=0, max_value=650),
            },
        )
    with col2:
        st.markdown("**Break-even uplift & headroom ratio**")
        breakeven = load_table("breakeven_uplift.csv")
        breakeven = breakeven.rename(columns={breakeven.columns[0]: "segment"})
        breakeven["segment"] = breakeven["segment"].map(
            lambda s: SEGMENT_LABELS.get(s, s)
        )
        min_ratio = breakeven.loc[breakeven["segment"] != "Total (blended)", "headroom_ratio"].min()
        breakeven_display = breakeven[["segment", "assumed_uplift_%", "breakeven_uplift_%", "headroom_ratio"]]
        st.dataframe(
            breakeven_display.style.apply(_riskiest_row_highlighter(min_ratio), axis=1).format({
                "assumed_uplift_%": "{:.2f}%", "breakeven_uplift_%": "{:.2f}%", "headroom_ratio": "{:.2f}x",
            }),
            use_container_width=True, hide_index=True,
            column_config={
                "segment": "Segment",
                "assumed_uplift_%": "Assumed",
                "breakeven_uplift_%": "Break-even",
                "headroom_ratio": "Headroom",
            },
        )

    finding(
        "<b>Headroom ratio</b> = assumed uplift / break-even uplift. Checkout abandoners "
        "(highlighted) have the smallest ratio <i>and</i> the largest budget share, so they carry "
        "the most risk if the uplift assumption is wrong -- which is why Experiment 1 targets "
        "them first."
    )
