"""Check-in funnel tab: cumulative funnel of never-bought returners."""

import pandas as pd
import streamlit as st

from ..charts import build_funnel_chart
from ..components import finding, section_header
from ..data import load_table, metric_from_report

CHART_CONFIG = {"displayModeBar": False}


def render(report_numbers: pd.DataFrame) -> None:
    section_header(
        "Session 11 check-in: funnel of never-bought returners",
        "Counted in <b>people</b>, cumulative: a person who reached checkout also counts toward "
        "every earlier step, so the steps never increase moving down the funnel.",
    )

    funnel = load_table("checkin_funnel_people_and_visits.csv")
    funnel = funnel.rename(columns={funnel.columns[0]: "step"})
    biggest_drop = metric_from_report(report_numbers, "Check-in: biggest funnel drop")
    biggest_drop_label = biggest_drop.split(" -> ")[1].split(" (")[0]

    fig = build_funnel_chart(funnel, biggest_drop_label)
    st.plotly_chart(fig, use_container_width=True, config=CHART_CONFIG)

    cart_or_later = funnel.loc[funnel["step"] == "Added to cart", "people"].iloc[0]
    col1, col2 = st.columns(2)
    with col1:
        finding(f"<b>Biggest drop-off:</b><br>{biggest_drop}")
    with col2:
        finding(
            f"<b>{cart_or_later:,} people</b> reached cart or checkout and left -- "
            "the warmest group in the funnel."
        )
