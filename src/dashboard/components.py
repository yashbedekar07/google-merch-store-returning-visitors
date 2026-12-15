"""Reusable Streamlit UI building blocks: KPI cards, section headers, callouts."""

import streamlit as st

from .config import BLUE


def kpi_card(col, label: str, value: str, sub: str = "", accent: str = BLUE) -> None:
    """Render one HTML KPI card inside a Streamlit column."""
    with col:
        st.markdown(
            f"""<div class="kpi" style="--accent:{accent}">
                   <div class="label"><span class="dot"></span>{label}</div>
                   <div class="value">{value}</div>
                   <div class="sub">{sub}</div>
               </div>""",
            unsafe_allow_html=True,
        )


def finding(text: str) -> None:
    """Render a styled callout box for a short takeaway."""
    st.markdown(f'<div class="finding">{text}</div>', unsafe_allow_html=True)


def section_header(title: str, subtitle: str = "") -> None:
    """Render a tab's section title and optional subtitle, consistently styled."""
    st.markdown(f'<div class="section-title">{title}</div>', unsafe_allow_html=True)
    if subtitle:
        st.markdown(f'<div class="section-sub">{subtitle}</div>', unsafe_allow_html=True)
