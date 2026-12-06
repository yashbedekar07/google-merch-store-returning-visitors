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
        .kpi .label {{ color: {INK_MUTED}; font-size: .78rem; font-weight: 600; text-transform: uppercase; letter-spacing: .02em; }}
        .kpi .value {{ color: {INK}; font-size: 1.9rem; font-weight: 800; margin-top: .15rem; }}
        .kpi .sub {{ color: {INK_MUTED}; font-size: .78rem; margin-top: .2rem; }}

        .finding {{
            background: #F7F8FA; border-left: 4px solid {ORANGE};
            padding: .85rem 1rem; border-radius: 8px; font-size: .92rem; color: {INK};
            margin: .6rem 0 1rem 0;
        }}
        .section-title {{ font-size: 1.3rem; font-weight: 700; color: {INK}; margin-bottom: .2rem; }}
        .section-sub {{ color: {INK_MUTED}; font-size: .9rem; margin-bottom: .8rem; }}

        [data-testid="stTabs"] button[role="tab"] {{ font-weight: 600; }}
        footer {{ visibility: hidden; }}
        </style>
        """,
        unsafe_allow_html=True,
    )
