"""About & data tab: ethics/data-protection notes, decision log, and data source."""

import streamlit as st

from ..components import section_header
from ..data import load_table


def render() -> None:
    section_header("Data protection & ethics")
    st.dataframe(load_table("ethics_table.csv"), use_container_width=True, hide_index=True)

    st.markdown(
        '<div class="section-title" style="margin-top:1rem;">Decision log</div>',
        unsafe_allow_html=True,
    )
    st.dataframe(load_table("decision_log.csv"), use_container_width=True, hide_index=True)

    st.markdown(
        '<div class="section-title" style="margin-top:1rem;">Data source</div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        "Google Analytics 4 sample dataset for the Google Merchandise Store "
        "(Google, BigQuery public datasets), 1 Nov 2020 - 31 Jan 2021. "
        "This dashboard shows only aggregated results computed in "
        "`Capstone_Final_Notebook.ipynb` -- the raw data pack is not published here, "
        "per the course's data-use terms."
    )
