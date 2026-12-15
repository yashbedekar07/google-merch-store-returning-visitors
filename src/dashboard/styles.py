"""Global CSS for the dashboard: hero header, KPI cards, and callout boxes."""

import streamlit as st

from .config import BLUE, INK, INK_MUTED, NAVY, ORANGE


def inject_global_styles() -> None:
    """Inject the dashboard's custom CSS once, near the top of the page."""
    st.markdown(
        f"""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
        html, body, [class*="css"] {{ font-family: 'Inter', sans-serif; }}
        .block-container {{ padding-top: 1.5rem; padding-bottom: 3rem; max-width: 1200px; }}
        [data-testid="stAppViewContainer"] {{ background: #F5F6F8; }}
        [data-testid="stHeader"] {{ background: transparent; }}

        .hero {{
            background: linear-gradient(135deg, {NAVY} 0%, #1f3a63 100%);
            padding: 2.1rem 2.3rem;
            border-radius: 18px;
            color: #ffffff;
            margin-bottom: 1.4rem;
            box-shadow: 0 10px 24px rgba(22,36,58,0.18);
        }}
        .hero .eyebrow {{
            text-transform: uppercase; letter-spacing: .08em; font-size: .72rem;
            font-weight: 700; color: {ORANGE}; margin-bottom: .5rem;
        }}
        .hero h1 {{ margin: 0 0 .5rem 0; font-size: 2.05rem; font-weight: 800; color: #fff; line-height: 1.2; }}
        .hero p {{ margin: 0; color: #c7d2e3; font-size: .95rem; }}
        .chips {{ margin-top: 1.1rem; }}
        .chip {{
            display: inline-block; background: rgba(255,255,255,0.12); color: #e8edf5;
            padding: .25rem .7rem; border-radius: 999px; font-size: .78rem; margin-right: .4rem;
            border: 1px solid rgba(255,255,255,0.18);
        }}

        .kpi {{
            background: #ffffff; border-radius: 14px; padding: 1.1rem 1.2rem;
            border: 1px solid #e9ebef; border-top: 3px solid var(--accent, {BLUE});
            box-shadow: 0 1px 2px rgba(16,24,40,0.04);
            height: 100%; min-height: 148px;
            display: flex; flex-direction: column; justify-content: flex-start;
            transition: box-shadow .15s ease, transform .15s ease;
        }}
        .kpi:hover {{ box-shadow: 0 6px 16px rgba(16,24,40,0.10); transform: translateY(-1px); }}
        .kpi .label {{
            color: {INK_MUTED}; font-size: .74rem; font-weight: 700; text-transform: uppercase;
            letter-spacing: .03em; display: flex; align-items: center; gap: .35rem;
        }}
        .kpi .label .dot {{
            width: 7px; height: 7px; border-radius: 50%; background: var(--accent, {BLUE});
            flex: none;
        }}
        .kpi .value {{ color: {INK}; font-size: 1.8rem; font-weight: 800; margin-top: .3rem; line-height: 1.15; }}
        .kpi .sub {{ color: {INK_MUTED}; font-size: .78rem; margin-top: .35rem; line-height: 1.35; }}

        .finding {{
            background: #ffffff; border-left: 4px solid {ORANGE};
            padding: .85rem 1.05rem; border-radius: 10px; font-size: .92rem; color: {INK};
            margin: .6rem 0 1rem 0;
            box-shadow: 0 1px 2px rgba(16,24,40,0.04);
        }}
        .section-title {{ font-size: 1.28rem; font-weight: 700; color: {INK}; margin-bottom: .2rem; }}
        .section-sub {{ color: {INK_MUTED}; font-size: .9rem; margin-bottom: .8rem; }}

        [data-testid="stTabs"] button[role="tab"] {{ font-weight: 600; }}
        [data-testid="stVerticalBlockBorderWrapper"] {{ border-radius: 14px; }}
        div[data-testid="stPlotlyChart"], div[data-testid="stDataFrame"], div[data-testid="stImage"] {{
            background: #ffffff; border-radius: 14px; padding: .9rem;
            border: 1px solid #e9ebef; box-shadow: 0 1px 2px rgba(16,24,40,0.04);
        }}
        footer {{ visibility: hidden; }}
        </style>
        """,
        unsafe_allow_html=True,
    )
