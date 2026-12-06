"""Measurement plan tab: weekday conversion patterns and the test-and-learn roadmap."""

import streamlit as st

from ..charts import build_weekday_chart
from ..components import section_header
from ..config import FIGURES_DIR
from ..data import load_table

CHART_CONFIG = {"displayModeBar": False}


def render() -> None:
    section_header("Time-to-purchase and weekday patterns")
    col1, col2 = st.columns(2)
    with col1:
        wk = load_table("weekday_conversion.csv")
        fig = build_weekday_chart(wk)
        st.plotly_chart(fig, use_container_width=True, config=CHART_CONFIG)
    with col2:
        st.image(str(FIGURES_DIR / "fig_time_to_purchase.png"), use_container_width=True)

    st.markdown(
        '<div class="section-title" style="margin-top:1rem;">Test-and-learn roadmap</div>',
        unsafe_allow_html=True,
    )
    experiments = load_table("experiments.csv")
    st.dataframe(
        experiments, use_container_width=True, hide_index=True,
        column_config={
            "n_per_arm": st.column_config.NumberColumn("n per arm", format="%d"),
            "baseline_%": st.column_config.NumberColumn("baseline %", format="%.2f%%"),
            "mde_pp": st.column_config.NumberColumn("MDE (pp)", format="%.1f"),
            "est_duration_months": st.column_config.NumberColumn("duration (months)", format="%.1f"),
        },
    )
