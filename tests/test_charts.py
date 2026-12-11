"""Unit tests for the pure Plotly chart-builder functions in src/dashboard/charts.py.

These run without a Streamlit session: the builders only take data in and
return a go.Figure, which is the point of keeping them separate from the
Streamlit rendering calls in src/dashboard/tabs/.
"""

import pandas as pd
import plotly.graph_objects as go

from src.dashboard.charts import (
    build_budget_chart,
    build_funnel_chart,
    build_monthly_trend_chart,
    build_rfm_treemap,
    build_segment_value_chart,
    build_target_options_chart,
    build_weekday_chart,
)
from src.dashboard.config import SEGMENT_COLORS, SEGMENT_ORDER


def test_monthly_trend_chart_has_two_series():
    fig = build_monthly_trend_chart(["Nov", "Dec", "Jan"], [2.86, 3.87, 2.45], [2.72, 3.45, 2.19])
    assert isinstance(fig, go.Figure)
    assert len(fig.data) == 2


def test_target_options_chart_plots_the_given_values():
    fig = build_target_options_chart("2.82", "3.3", "3.28")
    assert isinstance(fig, go.Figure)
    assert list(fig.data[0].y) == [2.82, 3.3, 3.28]


def test_funnel_chart_highlights_only_the_biggest_drop():
    funnel = pd.DataFrame({
        "step": ["Viewed product", "Added to cart", "Began checkout"],
        "people": [48422, 9022, 3480],
        "people_%": [100.0, 18.6, 7.2],
    })
    fig = build_funnel_chart(funnel, biggest_drop_label="Added to cart")
    colors = list(fig.data[0].marker.color)
    assert colors[1] != colors[0]
    assert colors[1] != colors[2]


def test_rfm_treemap_includes_every_segment():
    rfm = pd.DataFrame({
        "segment_name": ["Big spenders", "Loyal repeaters"],
        "size": [90, 330],
        "share_of_revenue_%": [15.5, 14.3],
    })
    fig = build_rfm_treemap(rfm)
    assert isinstance(fig, go.Figure)
    assert list(fig.data[0].labels) == ["Big spenders", "Loyal repeaters"]


def test_segment_value_chart_colors_match_shared_config():
    seg = pd.DataFrame({
        "segment": pd.Categorical(SEGMENT_ORDER, categories=SEGMENT_ORDER, ordered=True),
        "people": [1404, 2076, 9022, 35920],
        "expected_extra_revenue_usd": [14890, 8821, 6351, 7622],
    })
    fig = build_segment_value_chart(seg)
    assert list(fig.data[0].marker.color) == [SEGMENT_COLORS[s] for s in SEGMENT_ORDER]


def test_budget_chart_colors_match_shared_config():
    budget = pd.DataFrame({
        "segment": pd.Categorical(SEGMENT_ORDER, categories=SEGMENT_ORDER, ordered=True),
        "monthly_budget_usd": [1016, 158, 108, 0],
        "budget_share_%": [79.3, 12.3, 8.4, 0.0],
    })
    fig = build_budget_chart(budget)
    assert list(fig.data[0].marker.color) == [SEGMENT_COLORS[s] for s in SEGMENT_ORDER]


def test_weekday_chart_highlights_only_the_best_day():
    wk = pd.DataFrame({
        "weekday": ["Monday", "Friday", "Sunday"],
        "conversion_pct": [3.07, 3.73, 2.23],
        "visits": [1000, 1200, 800],
    })
    fig = build_weekday_chart(wk)
    colors = list(fig.data[0].marker.color)
    assert colors[1] != colors[0]
    assert colors[1] != colors[2]
