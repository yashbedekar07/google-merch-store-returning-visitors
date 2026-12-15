"""Plotly figure builders for the dashboard.

Each function is a pure function: given data in, it returns a go.Figure, with
no Streamlit calls. That keeps chart construction unit-testable (see
tests/test_charts.py) without a running Streamlit session, and keeps the
per-tab modules in src/dashboard/tabs/ focused on layout, not chart plumbing.
"""

import pandas as pd
import plotly.graph_objects as go

from .config import AQUA, BLUE, GREY, INK, ORANGE, SEGMENT_COLORS, SEGMENT_LABELS


def plotly_theme(fig: go.Figure, height: int = 380, legend: bool = False) -> go.Figure:
    """Apply the dashboard's consistent fonts, colors, and chrome to a figure.

    The legend (when a chart has one) sits below the plot, not above it --
    stacking it above the plot area collided with longer chart titles.
    """
    fig.update_layout(
        template="plotly_white",
        font=dict(family="Inter, sans-serif", color=INK, size=13),
        title=dict(font=dict(size=15)),
        margin=dict(l=10, r=30, t=50, b=60 if legend else 10),
        height=height,
        plot_bgcolor="white",
        paper_bgcolor="white",
        legend=dict(orientation="h", yanchor="top", y=-0.18, xanchor="left", x=0, font=dict(size=12)),
        hoverlabel=dict(bgcolor="white", font_size=13, font_family="Inter"),
    )
    fig.update_xaxes(showgrid=False, linecolor="#D7DBE0", automargin=True)
    fig.update_yaxes(showgrid=True, gridcolor="#EEF0F3", zeroline=False, automargin=True)
    return fig


def build_monthly_trend_chart(months: list, all_returning: list, never_bought: list) -> go.Figure:
    """Overview tab: old north star vs the fixed never-bought-returner metric, by month."""
    fig = go.Figure()
    fig.add_bar(
        name="All returning visits (original north star)", x=months, y=all_returning,
        marker_color=GREY, text=[f"{v:.2f}%" for v in all_returning], textposition="outside",
    )
    fig.add_bar(
        name="Never-bought returners (fixed metric)", x=months, y=never_bought,
        marker_color=ORANGE, text=[f"{v:.2f}%" for v in never_bought], textposition="outside",
    )
    fig.update_layout(
        title="Never-bought returners vs. all returning visits",
        barmode="group", yaxis_title="Conversion rate",
    )
    fig.update_yaxes(ticksuffix="%", range=[0, 5])
    return plotly_theme(fig, legend=True)


def build_target_options_chart(baseline: str, opt1: str, opt2: str) -> go.Figure:
    """Overview tab: the two honest 12-month targets derived from the fixed baseline."""
    fig = go.Figure(go.Bar(
        x=["Baseline", "Option 1", "Option 2"],
        y=[float(baseline), float(opt1), float(opt2)],
        marker_color=[GREY, BLUE, ORANGE],
        text=[f"{v}%" for v in [baseline, opt1, opt2]], textposition="outside",
        customdata=["current rate", "same extra volume", "same relative lift"],
        hovertemplate="%{x} (%{customdata})<br>%{y}%<extra></extra>",
    ))
    fig.update_layout(title="Two honest 12-month targets", yaxis_title="Conversion rate")
    fig.update_yaxes(ticksuffix="%", range=[0, 5.5])
    fig.update_xaxes(tickangle=0)
    return plotly_theme(fig)


def build_funnel_chart(funnel: pd.DataFrame, biggest_drop_label: str, height: int = 420) -> go.Figure:
    """Check-in funnel tab: cumulative people-counted funnel, biggest drop highlighted."""
    colors = [ORANGE if step == biggest_drop_label else BLUE for step in funnel["step"]]
    step_labels = [s.replace(" (+shipping)", "<br>(+shipping)") for s in funnel["step"]]
    fig = go.Figure(go.Bar(
        x=step_labels, y=funnel["people_%"],
        marker_color=colors,
        customdata=funnel[["people"]],
        text=[f"{p:,}<br>{pct:.1f}%" for p, pct in zip(funnel["people"], funnel["people_%"])],
        textposition="outside",
        hovertemplate="%{x}<br>%{customdata[0]:,} people (%{y:.1f}%)<extra></extra>",
    ))
    fig.update_layout(
        title="Check-in: funnel of never-bought returners, counted in people",
        yaxis_title="% of never-bought returners",
    )
    fig.update_yaxes(ticksuffix="%", range=[0, funnel["people_%"].max() * 1.35])
    fig.update_xaxes(tickangle=0)
    return plotly_theme(fig, height=height)


def build_rfm_treemap(rfm: pd.DataFrame, height: int = 340) -> go.Figure:
    """Segments tab: RFM/k-means clusters sized by buyer count, colored by revenue share."""
    fig = go.Figure(go.Treemap(
        labels=rfm["segment_name"], parents=[""] * len(rfm),
        values=rfm["size"],
        marker=dict(
            colors=rfm["share_of_revenue_%"], colorscale=[[0, "#cce3fd"], [1, BLUE]],
            showscale=False, line=dict(width=2, color="white"),
        ),
        text=[
            f"{name}<br>{size:,} buyers<br>{share:.1f}% of revenue"
            for name, size, share in zip(rfm["segment_name"], rfm["size"], rfm["share_of_revenue_%"])
        ],
        textinfo="text", textfont=dict(size=13, color="white"),
    ))
    fig.update_layout(title="Size (area) vs revenue share (color)")
    return plotly_theme(fig, height=height)


def build_segment_value_chart(seg: pd.DataFrame, height: int = 340) -> go.Figure:
    """Segments tab: expected extra revenue by funnel-depth segment."""
    colors = [SEGMENT_COLORS[s] for s in seg["segment"]]
    labels = [SEGMENT_LABELS[s] for s in seg["segment"]]
    fig = go.Figure(go.Bar(
        x=labels, y=seg["expected_extra_revenue_usd"],
        marker_color=colors,
        customdata=seg[["people"]],
        text=[f"${v:,.0f}" for v in seg["expected_extra_revenue_usd"]], textposition="outside",
        hovertemplate="%{x}<br>$%{y:,.0f} expected extra revenue<br>%{customdata[0]:,} people<extra></extra>",
    ))
    fig.update_layout(title="Expected extra revenue by segment", yaxis_title="USD")
    return plotly_theme(fig, height=height)


def build_budget_chart(budget: pd.DataFrame, height: int = 360) -> go.Figure:
    """Channels & budget tab: monthly budget allocation by segment."""
    colors = [SEGMENT_COLORS[s] for s in budget["segment"]]
    labels = [SEGMENT_LABELS[s] for s in budget["segment"]]
    fig = go.Figure(go.Bar(
        x=labels, y=budget["monthly_budget_usd"],
        marker_color=colors,
        customdata=budget[["budget_share_%"]],
        text=[f"${v:,.0f}" for v in budget["monthly_budget_usd"]], textposition="outside",
        hovertemplate="%{x}<br>$%{y:,.0f}/month (%{customdata[0]:.1f}% of budget)<extra></extra>",
    ))
    fig.update_layout(title="Monthly budget by segment", yaxis_title="USD / month")
    return plotly_theme(fig, height=height)


def build_weekday_chart(wk: pd.DataFrame, height: int = 360) -> go.Figure:
    """Measurement plan tab: returning-visit conversion by weekday, best day highlighted."""
    best = wk.loc[wk["conversion_pct"].idxmax(), "weekday"]
    fig = go.Figure(go.Bar(
        x=wk["weekday"], y=wk["conversion_pct"],
        marker_color=[ORANGE if d == best else BLUE for d in wk["weekday"]],
        customdata=wk[["visits"]],
        text=[f"{v:.2f}%" for v in wk["conversion_pct"]], textposition="outside",
        hovertemplate="%{x}<br>%{y:.2f}% conversion<br>%{customdata[0]:,} visits<extra></extra>",
    ))
    fig.update_layout(title="Returning-visit conversion by weekday", yaxis_title="Conversion rate")
    fig.update_yaxes(ticksuffix="%", range=[0, wk["conversion_pct"].max() * 1.3])
    return plotly_theme(fig, height=height)
