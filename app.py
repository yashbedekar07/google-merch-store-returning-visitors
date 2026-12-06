"""Streamlit dashboard for the capstone: Turning Returning Visitors into Buyers.

Reads only the derived, aggregate outputs the notebook already computed and
checked (capstone_data/outputs/tables, capstone_data/outputs/figures) -- never
raw or per-visit rows, which stay local per the course's data-use rules. The
handful of numbers embedded directly below (the Nov/Dec/Jan monthly series)
are themselves aggregate percentages recomputed from Capstone_Final_Notebook.ipynb
Section A, not a data export.
"""

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

OUT = "capstone_data/outputs/"
TABLES = OUT + "tables/"
FIG = OUT + "figures/"

NAVY, ORANGE, BLUE, AQUA, GREY = "#16243A", "#F47230", "#257DE0", "#00B894", "#9AA7B7"
INK, INK2 = "#191919", "#666666"

st.set_page_config(
    page_title="Google Merchandise Store - Returning Visitors",
    page_icon="📈",
    layout="wide",
)

# ---------------------------------------------------------------------------
# Styling
# ---------------------------------------------------------------------------
st.markdown(
    f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
    html, body, [class*="css"] {{ font-family: 'Inter', sans-serif; }}
    .block-container {{ padding-top: 1.5rem; max-width: 1200px; }}

    .hero {{
        background: linear-gradient(120deg, {NAVY} 0%, #1f3a63 100%);
        padding: 2rem 2.2rem;
        border-radius: 16px;
        color: #ffffff;
        margin-bottom: 1.6rem;
    }}
    .hero h1 {{ margin: 0 0 .4rem 0; font-size: 2rem; font-weight: 800; color: #fff; }}
    .hero p {{ margin: 0; color: #c7d2e3; font-size: .95rem; }}
    .chips {{ margin-top: .9rem; }}
    .chip {{
        display: inline-block; background: rgba(255,255,255,0.12); color: #e8edf5;
        padding: .25rem .7rem; border-radius: 999px; font-size: .78rem; margin-right: .4rem;
        border: 1px solid rgba(255,255,255,0.18);
    }}

    .kpi {{
        background: #ffffff; border-radius: 12px; padding: 1rem 1.1rem;
        border: 1px solid #ebedf0; border-left: 4px solid var(--accent, {BLUE});
        box-shadow: 0 1px 3px rgba(16,24,40,0.06);
        height: 100%;
    }}
    .kpi .label {{ color: {INK2}; font-size: .78rem; font-weight: 600; text-transform: uppercase; letter-spacing: .02em; }}
    .kpi .value {{ color: {INK}; font-size: 1.9rem; font-weight: 800; margin-top: .15rem; }}
    .kpi .sub {{ color: {INK2}; font-size: .78rem; margin-top: .2rem; }}

    .finding {{
        background: #F7F8FA; border-left: 4px solid {ORANGE};
        padding: .85rem 1rem; border-radius: 8px; font-size: .92rem; color: {INK};
        margin: .6rem 0 1rem 0;
    }}
    .section-title {{ font-size: 1.3rem; font-weight: 700; color: {INK}; margin-bottom: .2rem; }}
    .section-sub {{ color: {INK2}; font-size: .9rem; margin-bottom: .8rem; }}

    [data-testid="stTabs"] button[role="tab"] {{ font-weight: 600; }}
    footer {{ visibility: hidden; }}
    </style>
    """,
    unsafe_allow_html=True,
)


@st.cache_data
def load_table(name, **kwargs):
    return pd.read_csv(TABLES + name, **kwargs)


def plotly_theme(fig, height=380):
    fig.update_layout(
        template="plotly_white",
        font=dict(family="Inter, sans-serif", color=INK, size=13),
        margin=dict(l=10, r=10, t=50, b=10),
        height=height,
        plot_bgcolor="white",
        paper_bgcolor="white",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="left", x=0, font=dict(size=12)),
        hoverlabel=dict(bgcolor="white", font_size=13, font_family="Inter"),
    )
    fig.update_xaxes(showgrid=False, linecolor="#D7DBE0")
    fig.update_yaxes(showgrid=True, gridcolor="#EEF0F3", zeroline=False)
    return fig


def kpi_card(col, label, value, sub="", accent=BLUE):
    with col:
        st.markdown(
            f"""<div class="kpi" style="--accent:{accent}">
                   <div class="label">{label}</div>
                   <div class="value">{value}</div>
                   <div class="sub">{sub}</div>
               </div>""",
            unsafe_allow_html=True,
        )


def finding(text):
    st.markdown(f'<div class="finding">{text}</div>', unsafe_allow_html=True)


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


# ---------------------------------------------------------------------------
# Hero + KPI row
# ---------------------------------------------------------------------------
st.markdown(
    """
    <div class="hero">
        <h1>Turning Returning Visitors into Buyers</h1>
        <p>Marketing Analytics capstone &middot; Section 90, Team 2 &middot; Google Merchandise Store
        (GA4 sample dataset, Nov 2020 - Jan 2021)</p>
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
    metric_from_report("Never-bought-returner conversion, baseline (%)", "{:.2f}%"),
    "vs. 3.1% for all returning visits (old metric)", accent=ORANGE,
)
kpi_card(
    k2, "12-month target",
    metric_from_report("Proposed 12-month target, option 2 - same relative lift (%)", "{:.2f}%"),
    "same relative lift as the original plan", accent=BLUE,
)
kpi_card(
    k3, "Never-bought returners reached",
    metric_from_report("Check-in: never-bought returners, people", "{:,.0f}"),
    "counted in people, Session 11 check-in", accent=AQUA,
)
kpi_card(
    k4, "Reached cart or later",
    "3,480 people",
    "cumulative, the highest-value target group", accent=NAVY,
)

st.write("")

tab_overview, tab_funnel, tab_segments, tab_channels, tab_measure, tab_about = st.tabs(
    ["Overview", "Check-in funnel", "Segments", "Channels & budget", "Measurement plan", "About & data"]
)

# ---------------------------------------------------------------------------
# Overview
# ---------------------------------------------------------------------------
with tab_overview:
    st.markdown('<div class="section-title">Why we fixed the north-star metric</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-sub">The team\'s original north star counted <i>all</i> returning visits, '
        "including past buyers coming back to buy again. The professor's feedback asked us to isolate "
        "conversion for <b>never-bought returners</b> specifically, since that is our actual focus.</div>",
        unsafe_allow_html=True,
    )

    # Verified aggregate monthly series (Capstone_Final_Notebook.ipynb, Section A) -- not a data export.
    months = ["Nov 2020", "Dec 2020", "Jan 2021"]
    all_returning = [2.86, 3.87, 2.45]
    never_bought = [2.72, 3.45, 2.19]

    c1, c2 = st.columns([3, 2])
    with c1:
        fig = go.Figure()
        fig.add_bar(name="All returning visits (original north star)", x=months, y=all_returning,
                    marker_color=GREY, text=[f"{v:.2f}%" for v in all_returning], textposition="outside")
        fig.add_bar(name="Never-bought returners (fixed metric)", x=months, y=never_bought,
                    marker_color=ORANGE, text=[f"{v:.2f}%" for v in never_bought], textposition="outside")
        fig.update_layout(title="Never-bought returners convert lower than 'all returning visits'",
                           barmode="group", yaxis_title="Conversion rate")
        fig.update_yaxes(ticksuffix="%", range=[0, 5])
        plotly_theme(fig)
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
    with c2:
        baseline = metric_from_report("Never-bought-returner conversion, baseline (%)")
        opt1 = metric_from_report("Proposed 12-month target, option 1 - same extra volume (%)")
        opt2 = metric_from_report("Proposed 12-month target, option 2 - same relative lift (%)")
        fig2 = go.Figure(go.Bar(
            x=["Baseline", "Option 1\n(same volume)", "Option 2\n(same lift)"],
            y=[float(baseline), float(opt1), float(opt2)],
            marker_color=[GREY, BLUE, ORANGE],
            text=[f"{v}%" for v in [baseline, opt1, opt2]], textposition="outside",
        ))
        fig2.update_layout(title="Two honest 12-month targets", yaxis_title="Conversion rate")
        fig2.update_yaxes(ticksuffix="%", range=[0, 5.5])
        plotly_theme(fig2)
        st.plotly_chart(fig2, use_container_width=True, config={"displayModeBar": False})

    finding(
        "<b>What this means:</b> the never-bought-returner rate (2.82%) is lower than the old north star "
        "(3.1%), because that number also counted past buyers coming back -- who convert far higher. "
        "Two honest targets follow from the fix, rather than one number we happened to like."
    )

# ---------------------------------------------------------------------------
# Check-in funnel
# ---------------------------------------------------------------------------
with tab_funnel:
    st.markdown('<div class="section-title">Session 11 check-in: funnel of never-bought returners</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-sub">Counted in <b>people</b>, cumulative: a person who reached checkout also '
        "counts toward every earlier step, so the steps never increase moving down the funnel.</div>",
        unsafe_allow_html=True,
    )

    funnel = load_table("checkin_funnel_people_and_visits.csv")
    funnel = funnel.rename(columns={funnel.columns[0]: "step"})
    biggest_drop_label = metric_from_report("Check-in: biggest funnel drop").split(" -> ")[1].split(" (")[0]
    colors = [ORANGE if s == biggest_drop_label else BLUE for s in funnel["step"]]

    fig = go.Figure(go.Bar(
        x=funnel["step"], y=funnel["people_%"],
        marker_color=colors,
        customdata=funnel[["people"]],
        text=[f"{p:,}<br>{pct:.1f}%" for p, pct in zip(funnel["people"], funnel["people_%"])],
        textposition="outside",
        hovertemplate="%{x}<br>%{customdata[0]:,} people (%{y:.1f}%)<extra></extra>",
    ))
    fig.update_layout(title="Check-in: funnel of never-bought returners, counted in people", yaxis_title="% of never-bought returners")
    fig.update_yaxes(ticksuffix="%", range=[0, funnel["people_%"].max() * 1.35])
    plotly_theme(fig, height=420)
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

    c1, c2 = st.columns([2, 1])
    with c1:
        st.dataframe(funnel, use_container_width=True, hide_index=True)
    with c2:
        biggest_drop = metric_from_report("Check-in: biggest funnel drop")
        finding(f"<b>Biggest drop-off:</b><br>{biggest_drop}")
        finding("<b>3,480 people</b> reached cart or checkout and left -- the warmest group in the funnel.")

# ---------------------------------------------------------------------------
# Segments
# ---------------------------------------------------------------------------
with tab_segments:
    st.markdown('<div class="section-title">Who we\'re targeting</div>', unsafe_allow_html=True)

    c1, c2 = st.columns(2)
    with c1:
        st.markdown("**RFM clusters of buyers** (repeat-purchase value)")
        rfm = load_table("rfm_clusters.csv")
        fig = go.Figure(go.Treemap(
            labels=rfm["segment_name"], parents=[""] * len(rfm),
            values=rfm["size"],
            marker=dict(colors=rfm["share_of_revenue_%"], colorscale=[[0, "#cce3fd"], [1, BLUE]],
                        showscale=False, line=dict(width=2, color="white")),
            text=[f"{n}<br>{s:,} buyers<br>{r:.1f}% of revenue" for n, s, r in
                  zip(rfm["segment_name"], rfm["size"], rfm["share_of_revenue_%"])],
            textinfo="text", textfont=dict(size=13, color="white"),
        ))
        fig.update_layout(title="Size (area) vs revenue share (color)")
        plotly_theme(fig, height=340)
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
        st.image(FIG + "fig_rfm_elbow_silhouette.png", use_container_width=True)
        st.dataframe(rfm, use_container_width=True, hide_index=True)
    with c2:
        st.markdown("**Funnel-depth segments of never-bought returners**")
        seg = load_table("segment_value.csv")
        order = ["checkout_abandoner", "cart_abandoner", "viewer", "browser"]
        seg["segment"] = pd.Categorical(seg["segment"], categories=order, ordered=True)
        seg = seg.sort_values("segment")
        color_map = {"checkout_abandoner": ORANGE, "cart_abandoner": BLUE, "viewer": AQUA, "browser": GREY}
        fig = go.Figure(go.Bar(
            x=seg["segment"].astype(str), y=seg["expected_extra_revenue_usd"],
            marker_color=[color_map[s] for s in seg["segment"]],
            customdata=seg[["people"]],
            text=[f"${v:,.0f}" for v in seg["expected_extra_revenue_usd"]], textposition="outside",
            hovertemplate="%{x}<br>$%{y:,.0f} expected extra revenue<br>%{customdata[0]:,} people<extra></extra>",
        ))
        fig.update_layout(title="Expected extra revenue by segment (assumed uplift x AOV)", yaxis_title="USD")
        plotly_theme(fig, height=340)
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
        st.write("")
        st.dataframe(seg, use_container_width=True, hide_index=True)

    finding(
        "<b>Checkout abandoners</b> are the smallest group (1,404 people) but the highest expected value "
        "per person -- and, as the budget tab shows, the riskiest to get wrong."
    )

# ---------------------------------------------------------------------------
# Channels & budget
# ---------------------------------------------------------------------------
with tab_channels:
    st.markdown('<div class="section-title">Budget, built bottom-up from a stated cost-per-person assumption</div>', unsafe_allow_html=True)

    budget = load_table("budget_plan.csv")
    order = ["checkout_abandoner", "cart_abandoner", "viewer", "browser"]
    budget["segment"] = pd.Categorical(budget["segment"], categories=order, ordered=True)
    budget = budget.sort_values("segment")
    color_map = {"checkout_abandoner": ORANGE, "cart_abandoner": BLUE, "viewer": AQUA, "browser": GREY}

    c1, c2 = st.columns([3, 2])
    with c1:
        fig = go.Figure(go.Bar(
            x=budget["segment"].astype(str), y=budget["monthly_budget_usd"],
            marker_color=[color_map[s] for s in budget["segment"]],
            customdata=budget[["budget_share_%"]],
            text=[f"${v:,.0f}" for v in budget["monthly_budget_usd"]], textposition="outside",
            hovertemplate="%{x}<br>$%{y:,.0f}/month (%{customdata[0]:.1f}% of budget)<extra></extra>",
        ))
        fig.update_layout(title="Monthly budget by segment", yaxis_title="USD / month")
        plotly_theme(fig, height=360)
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
    with c2:
        total_budget = metric_from_report("Monthly budget, derived bottom-up + 20% contingency (USD)", "${:,.0f}")
        st.markdown(
            f"""<div class="kpi" style="--accent:{NAVY}">
                   <div class="label">Total monthly budget</div>
                   <div class="value">{total_budget}</div>
                   <div class="sub">bottom-up + 20% contingency buffer</div>
               </div>""",
            unsafe_allow_html=True,
        )
        st.write("")
        budget_display = budget.assign(segment=budget["segment"].astype(str))[
            ["segment", "people", "monthly_budget_usd", "budget_share_%"]
        ]
        st.dataframe(budget_display, use_container_width=True, hide_index=True)

    st.write("")
    c1, c2 = st.columns(2)
    with c1:
        st.markdown("**ROI scenarios** (low / base / high uplift)")
        roi = load_table("roi_scenarios.csv")
        roi = roi.rename(columns={roi.columns[0]: "scenario"})
        st.dataframe(
            roi, use_container_width=True, hide_index=True,
            column_config={
                "ROI_%": st.column_config.ProgressColumn("ROI %", format="%.1f%%", min_value=0, max_value=650),
            },
        )
    with c2:
        st.markdown("**Break-even uplift & headroom ratio**")
        breakeven = load_table("breakeven_uplift.csv")
        breakeven = breakeven.rename(columns={breakeven.columns[0]: "segment"})

        def _highlight_riskiest(row):
            is_min = row["segment"] != "Total (blended)" and row["headroom_ratio"] == breakeven.loc[
                breakeven["segment"] != "Total (blended)", "headroom_ratio"].min()
            return [f"background-color: #FDEEE6" if is_min else "" for _ in row]

        st.dataframe(
            breakeven.style.apply(_highlight_riskiest, axis=1).format({
                "assumed_uplift_%": "{:.2f}%", "breakeven_uplift_%": "{:.2f}%",
                "headroom_pp": "{:.2f}", "headroom_ratio": "{:.2f}x",
            }),
            use_container_width=True, hide_index=True,
        )
    finding(
        "<b>Headroom ratio</b> = assumed uplift / break-even uplift. Checkout abandoners (highlighted) "
        "have the smallest ratio <i>and</i> the largest budget share, so they carry the most risk if the "
        "uplift assumption is wrong -- which is why Experiment 1 targets them first."
    )

# ---------------------------------------------------------------------------
# Measurement plan
# ---------------------------------------------------------------------------
with tab_measure:
    st.markdown('<div class="section-title">Time-to-purchase and weekday patterns</div>', unsafe_allow_html=True)
    c1, c2 = st.columns(2)
    with c1:
        wk = load_table("weekday_conversion.csv")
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
        plotly_theme(fig, height=360)
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
    with c2:
        st.image(FIG + "fig_time_to_purchase.png", use_container_width=True)

    st.markdown('<div class="section-title" style="margin-top:1rem;">Test-and-learn roadmap</div>', unsafe_allow_html=True)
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

# ---------------------------------------------------------------------------
# About & data
# ---------------------------------------------------------------------------
with tab_about:
    st.markdown('<div class="section-title">Data protection & ethics</div>', unsafe_allow_html=True)
    st.dataframe(load_table("ethics_table.csv"), use_container_width=True, hide_index=True)

    st.markdown('<div class="section-title" style="margin-top:1rem;">Decision log</div>', unsafe_allow_html=True)
    st.dataframe(load_table("decision_log.csv"), use_container_width=True, hide_index=True)

    st.markdown('<div class="section-title" style="margin-top:1rem;">Data source</div>', unsafe_allow_html=True)
    st.markdown(
        "Google Analytics 4 sample dataset for the Google Merchandise Store "
        "(Google, BigQuery public datasets), 1 Nov 2020 - 31 Jan 2021. "
        "This dashboard shows only aggregated results computed in "
        "`Capstone_Final_Notebook.ipynb` -- the raw data pack is not published here, "
        "per the course's data-use terms."
    )
