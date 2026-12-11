"""Segments tab: RFM clusters of buyers and funnel-depth segments of never-bought returners."""

import pandas as pd
import streamlit as st

from ..charts import build_rfm_treemap, build_segment_value_chart
from ..components import finding, section_header
from ..config import FIGURES_DIR, SEGMENT_ORDER
from ..data import load_table

CHART_CONFIG = {"displayModeBar": False}


def render() -> None:
    section_header("Who we're targeting")

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("**RFM clusters of buyers** (repeat-purchase value)")
        rfm = load_table("rfm_clusters.csv")
        fig = build_rfm_treemap(rfm)
        st.plotly_chart(fig, use_container_width=True, config=CHART_CONFIG)
        st.image(str(FIGURES_DIR / "fig_rfm_elbow_silhouette.png"), use_container_width=True)
        st.dataframe(rfm, use_container_width=True, hide_index=True)
    with col2:
        st.markdown("**Funnel-depth segments of never-bought returners**")
        seg = load_table("segment_value.csv")
        seg["segment"] = pd.Categorical(seg["segment"], categories=SEGMENT_ORDER, ordered=True)
        seg = seg.sort_values("segment")
        fig = build_segment_value_chart(seg)
        st.plotly_chart(fig, use_container_width=True, config=CHART_CONFIG)
        st.write("")
        st.dataframe(seg, use_container_width=True, hide_index=True)

    finding(
        "<b>Checkout abandoners</b> are the smallest group (1,404 people) but the highest expected "
        "value per person -- and, as the budget tab shows, the riskiest to get wrong."
    )
    finding(
        "<b>Browsers</b> (grey) get no paid or email channel -- their expected extra revenue is "
        "organic, not something this budget creates. It's shown for context, not as spend-driven value."
    )
